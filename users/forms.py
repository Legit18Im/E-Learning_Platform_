


# users/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm # <-- Import this
from .models import Profile

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']


class MyPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add styling classes to the form fields
        self.fields['old_password'].widget.attrs.update({'placeholder': 'Enter your old password'})
        self.fields['new_password1'].widget.attrs.update({'placeholder': 'Enter a new password'})
        self.fields['new_password2'].widget.attrs.update({'placeholder': 'Confirm your new password'})