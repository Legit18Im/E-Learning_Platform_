from django.contrib import admin
from .models import Course, Section, Lesson, Cart, Enrollment, Review, LessonProgress
from decimal import Decimal  # <-- ✅ IMPORT 'Decimal'

# --- This is the admin for Lessons (goes inside Sections) ---
class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1 # Show 1 extra empty lesson form by default

# --- This is the admin for Sections (goes inside Courses) ---
class SectionInline(admin.StackedInline): # StackedInline looks a bit cleaner
    model = Section
    extra = 1 # Show 1 extra empty section form by default

# --- This is the main admin page for your Courses ---
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    
    list_display = ('title', 'instructor', 'price', 'platform_fee', 'category', 'is_published') 
    search_fields = ('title', 'instructor__username')
    list_filter = ('is_published', 'instructor', 'category') 
    ordering = ('title',)
    list_editable = ('is_published',) 
    inlines = [SectionInline]

    # This is the new function to calculate our 30% platform fee
    def platform_fee(self, obj):
        # ✅ FIX: Multiply by a Decimal('0.30') instead of a float 0.30
        fee = obj.price * Decimal('0.30')
        return f"₹{fee:.2f}"
    
    platform_fee.short_description = "Platform Fee (30%)"

# --- This is the admin for Sections (with Lessons inside) ---
@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order')
    inlines = [LessonInline] # Lets you add Lessons directly inside a Section

# --- Register all your other models so you can see them ---
@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'section', 'order')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'rating', 'created_at')

admin.site.register(Cart)
admin.site.register(Enrollment)
admin.site.register(LessonProgress)