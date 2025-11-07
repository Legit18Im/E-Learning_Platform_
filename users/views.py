# users/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile, Badge, UserBadge # <-- Make sure Badge & UserBadge are imported
from .forms import UserUpdateForm, ProfileUpdateForm, MyPasswordChangeForm
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html', {'show_login': True})

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')
        role  = request.POST.get('role')

        if not role:
             messages.error(request, 'You must select a role (Student or Instructor).')
             return render(request, 'login.html', {'show_login': False})

        if password != confirm:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'login.html', {'show_login': False})

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'login.html', {'show_login': False})

        user = User.objects.create_user(username=username, password=password)
        Profile.objects.get_or_create(user=user, defaults={'role': role})
        messages.success(request, 'Signup successful! You can now log in.')
        return redirect('login')

    return render(request, 'login.html', {'show_login': False})

def logout_view(request):
    logout(request)
    messages.info(request,'Logged Out Successfully')
    return redirect('login')

@login_required
def edit_profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)
    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'edit_profile.html', context)

@login_required
def change_password_view(request):
    if request.method == 'POST':
        form = MyPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user) 
            messages.success(request, 'Your password was successfully updated!')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the error(s) below.')
    else:
        form = MyPasswordChangeForm(request.user)
    context = {
        'form': form
    }
    return render(request, 'change_password.html', context)

# --- ✅ NEW FUNCTION ADDED ---
@login_required
def my_badges_view(request):
    # Get all badges this user has earned
    user_badges = UserBadge.objects.filter(user=request.user)
    
    context = {
        'user_badges': user_badges
    }
    return render(request, 'my_badges.html', context)