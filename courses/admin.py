from django.contrib import admin
from .models import Course

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'price','video')  # ✅ columns to show in list
    search_fields = ('title', 'instructor')          # ✅ search by these fields
    list_filter = ('instructor',)                    # ✅ filter by instructor
    ordering = ('title',)                            # ✅ sort alphabetically
