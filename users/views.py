# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib import messages
# from django.contrib.auth import authenticate, login, logout

# # --- SIGNUP ---
# def signup_view(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST.get('email', '')
#         password = request.POST['password']
#         confirm_password = request.POST['confirm_password']

#         if password != confirm_password:
#             messages.error(request, "Passwords do not match.")
#             return redirect('signup')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists.")
#             return redirect('signup')

#         user = User.objects.create_user(username=username, email=email, password=password)
#         login(request, user)
#         messages.success(request, f"Welcome {username}, your account has been created successfully!")
#         return redirect('home')

#     return render(request, 'signup.html')


# # --- LOGIN ---
# # def login_view(request):
# #     if request.method == 'POST':
# #         username = request.POST['username']
# #         password = request.POST['password']

# #         user = authenticate(request, username=username, password=password)

# #         if user is not None:
# #             login(request, user)
# #             messages.success(request, f"Welcome back, {username}!")
# #             return redirect('home')
# #         else:
# #             messages.error(request, "Invalid username or password.")
# #             return redirect('login')

# #     return render(request, 'login.html')



# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             messages.success(request, 'Login successful!')
#             return redirect('home')
#         else:
#             messages.error(request, 'Invalid username or password.')

#     return render(request, 'login.html')



# # --- LOGOUT ---
# def logout_view(request):
#     logout(request)
#     messages.success(request, "You have been logged out successfully.")
#     return redirect('login')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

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
    return render(request, 'login.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')

        if password != confirm:
            messages.error(request, 'Passwords do not match!')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('signup')

        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, 'Signup successful! You can now log in.')
        return redirect('login')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

