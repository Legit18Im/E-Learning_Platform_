# elearning_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Import views from both apps
from courses import views as course_views
from users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- Main Page URLs ---
    path('', course_views.home, name='home'),
    path('about/', course_views.about, name='about'),
    path('contact/', course_views.contact, name='contact'),
    path('courses/', course_views.course_list, name='courses'),
    path('course/<int:course_id>/', course_views.course_detail_view, name='course_detail'),

    # --- User Auth URLs ---
    path('signup/', user_views.signup_view, name='signup'),
    path('login/', user_views.login_view, name='login'),
    path('logout/', user_views.logout_view, name='logout'),

    # --- Cart & Checkout URLs ---
    path('add-to-cart/<int:course_id>/', course_views.add_to_cart, name='add_to_cart'),
    path('cart/', course_views.cart_view, name='cart'),
    path('remove-from-cart/<int:course_id>/', course_views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', course_views.checkout_view, name='checkout'),
    
    # --- Student URLs ---
    path('my-courses/', course_views.my_courses_view, name='my_courses'),
    path('course/<int:course_id>/play/', course_views.play_course_view, name='play_course'),
    path('lesson/<int:lesson_id>/mark-complete/', course_views.mark_lesson_complete_view, name='mark_lesson_complete'),
    
    # --- Review URL ---
    path('course/<int:course_id>/submit-review/', course_views.submit_review_view, name='submit_review'),

    # --- Profile URLs ---
    path('profile/', course_views.profile_view, name='profile'),
    path('profile/edit/', user_views.edit_profile_view, name='edit_profile'),
    path('profile/change-password/', user_views.change_password_view, name='change_password'),
    path('profile/my-badges/', user_views.my_badges_view, name='my_badges'),

    # --- Instructor URLs ---
    path('instructor/dashboard/', course_views.instructor_dashboard_view, name='instructor_dashboard'),
    path('instructor/upload/', course_views.upload_course_view, name='upload_course'),
    path('instructor/edit-course/<int:course_id>/', course_views.edit_course_view, name='edit_course'),
    path('instructor/delete-course/<int:course_id>/', course_views.delete_course_view, name='delete_course'),

    # --- ✅ NEW CHATBOT URL ---
    path('chatbot-response/', course_views.chatbot_response_view, name='chatbot_response'),
]

# This part handles media (profile pics, course videos)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)