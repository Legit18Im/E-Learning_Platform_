# courses/forms.py
from django import forms
from .models import Course, Review 

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        
        # We need to list all the fields that the instructor
        # will fill out when creating or editing a course.
        fields = [
            'title',         # The main title of the course
            'description',   # The long description (we'll make this bigger)
            'price',         # The course price
            'category',      # The category dropdown (Web Dev, Python, etc.)
            'thumbnail',     # The cover image for the course card
        ]
        
        # 'widgets' lets us style the form fields
        widgets = {
            # This makes the description box 3 rows tall instead of just one line
            'description': forms.Textarea(attrs={'rows': 3}),
        }



class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'price', 'category', 'thumbnail']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

# ---  NEW FORM ADDED ---
class ReviewForm(forms.ModelForm):
    # We use a NumberInput with min/max attributes for the star rating
    rating = forms.IntegerField(
        min_value=1, 
        max_value=5, 
        widget=forms.NumberInput(attrs={'type':'range', 'min':'1', 'max':'5', 'step':'1'})
    )
    comment = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your review here...'}),
        required=False
    )

    class Meta:
        model = Review
        fields = ['rating', 'comment']