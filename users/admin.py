from django.contrib import admin
# Import your models
from .models import Profile, Badge, UserBadge

# We'll customize the Badge admin to show important fields
class BadgeAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'courses_required')

# We'll customize the UserBadge admin too
class UserBadgeAdmin(admin.ModelAdmin):
    list_display = ('user', 'badge', 'earned_on')
    list_filter = ('badge', 'user')

# Register your models with the admin site
admin.site.register(Profile)
admin.site.register(Badge, BadgeAdmin)
admin.site.register(UserBadge, UserBadgeAdmin)