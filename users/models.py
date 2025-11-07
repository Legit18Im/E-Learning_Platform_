from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('instructor', 'Instructor'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    
    # Stores the profile picture. 'upload_to' specifies the subfolder in 'media/'.
    # 'default' provides a fallback image if none is uploaded.
    image = models.ImageField(default='profile_pics/default.jpg', upload_to='profile_pics/')

    def __str__(self):
        return f"{self.user.username} - {self.role}"

# --- ✅ NEW BADGE MODELS ADDED ---

class Badge(models.Model):
    # This is the name of the badge, e.g., "Level 1: Novice"
    name = models.CharField(max_length=100)
    # A short description of what the badge is for
    description = models.CharField(max_length=255)
    # The image for the badge (e.g., a bronze medal icon)
    image = models.ImageField(upload_to='badge_icons/')
    # The number of courses a user must complete to earn this badge
    courses_required = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['courses_required'] # Order badges by level

    def __str__(self):
        return self.name

class UserBadge(models.Model):
    # The user who earned the badge
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # The badge that was earned
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE)
    # The date the badge was awarded
    earned_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        # A user can only earn each specific badge once
        unique_together = ('user', 'badge')

    def __str__(self):
        return f"{self.user.username} earned {self.badge.name}"