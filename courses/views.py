
# courses/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count, Avg
from django.db.models import Q # For OR filtering
from decimal import Decimal
from django.http import JsonResponse # <-- ADD THIS IMPORT

# --- Model & Form Imports ---
from .models import Course, Cart, Enrollment, Section, Lesson, LessonProgress, Review
from users.models import Profile, Badge, UserBadge
from .forms import CourseForm, ReviewForm

# --- Main Page Views ---

def home(request):
    all_published_courses = Course.objects.filter(is_published=True) 
    
    # --- 1. STATS LOGIC (for the banner) ---
    total_courses = all_published_courses.count()
    total_students = Enrollment.objects.values('user').distinct().count()
    avg_rating_aggregate = Review.objects.aggregate(avg_rating=Avg('rating'))
    avg_rating = avg_rating_aggregate['avg_rating']
    
    if avg_rating is not None:
        formatted_rating = f"{avg_rating:.1f}"
    else:
        formatted_rating = "N/A"
    
    # --- 2. RECOMMENDATION LOGIC ---
    trending_now = all_published_courses.annotate(
        enroll_count=Count('enrollment')
    ).order_by('-enroll_count')[:6] # Top 6 courses by enrollment
    
    recommended_for_user = []
    
    if request.user.is_authenticated:
        # Find courses the user is currently enrolled in
        user_enrolled_courses = Enrollment.objects.filter(user=request.user).values_list('course', flat=True)
        
        if user_enrolled_courses:
            # Find all other users who also enrolled in the same courses (collaborative filtering principle)
            similar_user_ids = Enrollment.objects.filter(
                course__in=user_enrolled_courses
            ).exclude(user=request.user).values_list('user', flat=True).distinct()
            
            if similar_user_ids:
                # Find the courses those similar users enrolled in (that the current user hasn't)
                recommended_for_user = Course.objects.filter(
                    enrollment__user__in=similar_user_ids,
                    is_published=True
                ).exclude(id__in=user_enrolled_courses).distinct().annotate(
                    recommend_count=Count('enrollment')
                ).order_by('-recommend_count')[:6] # Top 6 recommendations
    
    # If the user is logged out or we can't find a recommendation, show high-rated trending courses
    if not recommended_for_user:
        recommended_for_user = all_published_courses.annotate(
            avg_rating=Avg('reviews__rating')
        ).order_by('-avg_rating')[:6]


    # --- 3. FILTERING LOGIC (for featured courses) ---
    courses = all_published_courses # Start filtering from published courses
    
    search = request.GET.get('search')
    category = request.GET.get('category')
    sort = request.GET.get('sort')

    if search:
        # Combined search by title OR description
        courses = courses.filter(Q(title__icontains=search) | Q(description__icontains=search))
    if category and category != "":
        courses = courses.filter(category__iexact=category)
    if sort == "price_low":
        courses = courses.order_by('price')
    elif sort == "price_high":
        courses = courses.order_by('-price')
    elif sort == "title":
        courses = courses.order_by('title')

    # --- RETURN CONTEXT UPDATED ---
    return render(request, 'home.html', {
        'courses': courses,
        'search': search,
        'category': category,
        'sort': sort,
        # STATS CONTEXT
        'total_courses': total_courses,
        'total_students': total_students,
        'avg_rating': formatted_rating,
        # RECOMMENDATIONS CONTEXT
        'recommended_for_user': recommended_for_user,
        'trending_now': trending_now,
    })

def course_list(request):
    courses = Course.objects.filter(is_published=True) 
    category_names = courses.values_list('category', flat=True).distinct()
    courses_by_category = {}
    
    for category in category_names:
        courses_in_category = courses.filter(category=category)
        courses_by_category[category] = courses_in_category

    context = {
        'courses_by_category': courses_by_category,
    }
    return render(request, 'courses.html', context)

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request, 'contact.html')

def course_detail_view(request, course_id):
    course = get_object_or_404(Course, id=course_id, is_published=True)
    sections = course.sections.all()
    reviews = course.reviews.all()
    review_form = ReviewForm()
    
    user_can_review = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
        has_not_reviewed = not Review.objects.filter(user=request.user, course=course).exists()
        if is_enrolled and has_not_reviewed:
            user_can_review = True

    context = {
        'course': course,
        'sections': sections,
        'reviews': reviews,
        'review_form': review_form,
        'user_can_review': user_can_review,
    }
    return render(request, 'course_detail.html', context)


# --- Cart & Checkout Views ---

@login_required
def add_to_cart(request, course_id):
    course = get_object_or_404(Course, id=course_id, is_published=True) 
    cart_item, created = Cart.objects.get_or_create(user=request.user, course=course)
    
    if not created:
        messages.info(request, 'That course is already in your cart.')
    else:
        messages.success(request, 'Course added to your cart.')
        
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = cart_items.aggregate(total=Sum('course__price'))['total'] or 0.00
    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'cart.html', context)

@login_required
def remove_from_cart(request, course_id):
    cart_item = get_object_or_404(Cart, user=request.user, course_id=course_id)
    cart_item.delete()
    return redirect('cart')

@login_required
def checkout_view(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = cart_items.aggregate(total=Sum('course__price'))['total'] or 0.00

    if not cart_items:
        messages.error(request, "Your cart is empty.")
        return redirect('cart')

    if request.method == 'POST':
        for item in cart_items:
            if item.course.is_published: 
                Enrollment.objects.get_or_create(
                    user=request.user,
                    course=item.course
                )
        cart_items.delete()
        messages.success(request, "Your purchase was successful! You are now enrolled in the courses.")
        return redirect('my_courses')

    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'checkout.html', context)

# --- Student/User Views ---

@login_required
def my_courses_view(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    courses_with_progress = []
    
    completed_courses_count = 0

    for enrollment in enrollments:
        course = enrollment.course
        total_lessons = Lesson.objects.filter(section__course=course).count()
        completed_lessons = LessonProgress.objects.filter(
            user=request.user,
            lesson__section__course=course,
            completed=True
        ).count()
        
        progress_percentage = 0
        if total_lessons > 0:
            progress_percentage = int((completed_lessons / total_lessons) * 100)
        
        if progress_percentage == 100:
            completed_courses_count += 1

        courses_with_progress.append({
            'enrollment': enrollment,
            'progress': progress_percentage
        })

    newly_earned_badges = []
    all_badges = Badge.objects.all().order_by('courses_required')
    
    for badge in all_badges:
        if completed_courses_count >= badge.courses_required:
            user_badge, created = UserBadge.objects.get_or_create(user=request.user, badge=badge)
            if created:
                newly_earned_badges.append(badge)

    context = {
        'courses_with_progress': courses_with_progress,
        'newly_earned_badges': newly_earned_badges,
    }
    return render(request, 'my_courses.html', context)


@login_required
def play_course_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    try:
        Enrollment.objects.get(user=request.user, course=course)
    except Enrollment.DoesNotExist:
        messages.error(request, "You are not enrolled in this course.")
        return redirect('my_courses')

    sections = course.sections.all()
    lesson_id = request.GET.get('lesson_id')
    current_lesson = None

    if lesson_id:
        try:
            current_lesson = Lesson.objects.get(id=lesson_id, section__course=course)
        except Lesson.DoesNotExist:
            pass 
    if not current_lesson:
        if sections.exists() and sections.first().lessons.exists():
            current_lesson = sections.first().lessons.first()

    completed_lessons_qs = LessonProgress.objects.filter(
        user=request.user, 
        lesson__section__course=course, 
        completed=True
    )
    completed_lesson_ids = set(completed_lessons_qs.values_list('lesson_id', flat=True))

    context = {
        'course': course,
        'sections': sections,
        'current_lesson': current_lesson,
        'completed_lesson_ids': completed_lesson_ids,
    }
    return render(request, 'play_course.html', context)


@login_required
def mark_lesson_complete_view(request, lesson_id):
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, id=lesson_id)
        course = lesson.section.course

        try:
            Enrollment.objects.get(user=request.user, course=course)
        except Enrollment.DoesNotExist:
            messages.error(request, "You are not enrolled in this course.")
            return redirect('my_courses')
        
        progress, created = LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
        progress.completed = True
        progress.save()
        
        messages.success(request, f"Lesson '{lesson.title}' marked as complete!")
        
        return redirect('play_course', course_id=course.id)
    else:
        return redirect('home')


@login_required
def submit_review_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        try:
            Enrollment.objects.get(user=request.user, course=course)
        except Enrollment.DoesNotExist:
            messages.error(request, "You must be enrolled to review this course.")
            return redirect('course_detail', course_id=course.id)

        form = ReviewForm(request.POST)
        if form.is_valid():
            if Review.objects.filter(user=request.user, course=course).exists():
                messages.error(request, "You have already reviewed this course.")
                return redirect('course_detail', course_id=course.id)

            review = form.save(commit=False)
            review.user = request.user
            review.course = course
            review.save()
            messages.success(request, "Your review has been submitted.")
            return redirect('course_detail', course_id=course.id)
        else:
            messages.error(request, "Invalid rating. Please select 1-5 stars.")
            return redirect('course_detail', course_id=course.id)
    
    return redirect('course_detail', course_id=course.id)


@login_required
def profile_view(request):
    user_badges = UserBadge.objects.filter(user=request.user)
    context = {
        'user_badges': user_badges
    }
    return render(request, 'profile.html', context)

# --- Instructor Views ---

@login_required
def instructor_dashboard_view(request):
    try:
        profile = request.user.profile
        if profile.role != 'instructor':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('home')
    except Profile.DoesNotExist:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')

    instructor_courses = Course.objects.filter(instructor=request.user)
    
    all_enrollments = Enrollment.objects.filter(course__in=instructor_courses)
    total_courses = instructor_courses.count()
    total_students = all_enrollments.values('user').distinct().count()
    total_revenue = all_enrollments.aggregate(total=Sum('course__price'))['total'] or 0.00

    courses_with_stats = instructor_courses.annotate(
        enrollment_count=Count('enrollment')
    )
    
    course_data_list = []
    for course in courses_with_stats:
        revenue = course.price * course.enrollment_count
        course_data_list.append({
            'course': course,
            'enrollment_count': course.enrollment_count,
            'revenue': revenue
        })

    context = {
        'course_data_list': course_data_list,
        'total_courses': total_courses,
        'total_students': total_students,
        'total_revenue': total_revenue
    }
    return render(request, 'instructor_dashboard.html', context)


@login_required
def upload_course_view(request):
    try:
        if request.user.profile.role != 'instructor':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('home')
    except Profile.DoesNotExist:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.is_published = False 
            course.save()
            messages.success(request, 'Your new course has been submitted for review! An admin will approve it shortly.')
            return redirect('instructor_dashboard')
    else:
        form = CourseForm()
    
    return render(request, 'upload_course.html', {'form': form})

@login_required
def edit_course_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if course.instructor != request.user:
        messages.error(request, 'You do not have permission to edit this course.')
        return redirect('instructor_dashboard')

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            course = form.save(commit=False)
            course.is_published = False
            course.save()
            messages.success(request, 'Your course has been updated and is pending re-approval.')
            return redirect('instructor_dashboard')
    else: # <-- This 'else' must align with the 'if request.method == 'POST':' above
        form = CourseForm(instance=course) 

    context = {
        'form': form,
        'course': course
    }
    return render(request, 'edit_course.html', context)


@login_required
def delete_course_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if course.instructor != request.user:
        messages.error(request, 'You do not have permission to delete this course.')
        return redirect('instructor_dashboard')

    if request.method == 'POST':
        course.delete()
        messages.success(request, f'The course "{course.title}" has been deleted.')
        return redirect('instructor_dashboard')

    return render(request, 'delete_course_confirm.html', {'course': course})


# --- ✅ NEW CHATBOT VIEW (The "Brain") ---

def chatbot_response_view(request):
    # Get the user's message from the 'message' parameter
    user_message = request.GET.get('message', '').lower()
    
    # This is our rule-based "brain". We'll set a default response first.
    response_message = "I'm sorry, I don't understand that. You can ask me about 'courses', 'pricing', 'badges', or 'passwords'."

    # --- Define the rules ---
    if 'hello' in user_message or 'hi' in user_message:
        response_message = "Hello! How can I help you today? You can ask about courses, pricing, or your account."
    
    elif 'password' in user_message or 'reset' in user_message:
        response_message = "You can reset your password by going to the login page and clicking 'Forgot Password'. If you are logged in, you can change it on your 'My Profile' page."
    
    elif 'price' in user_message or 'cost' in user_message or 'how much' in user_message:
        response_message = "You can see the prices for all available courses on our 'Courses' page. Just add a course to your cart to begin!"
    
    elif 'enroll' in user_message or 'buy' in user_message:
        response_message = "It's easy to enroll! Just find a course you like, click 'Add to Cart', and then go to your cart to check out."
    
    elif 'badges' in user_message or 'rewards' in user_message:
        response_message = "You can earn badges by completing 100% of a course. You can see all your earned badges on your 'My Profile' page."
    
    elif 'instructor' in user_message or 'teach' in user_message:
        response_message = "If you are an instructor, you can upload and manage your courses from your 'Instructor Dashboard'. You can sign up as an instructor on the 'Signup' page."

    elif 'bye' in user_message or 'thanks' in user_message or 'thank you' in user_message:
        response_message = "You're welcome! Have a great day."

    # Send the chosen response back as JSON
    return JsonResponse({'response': response_message})