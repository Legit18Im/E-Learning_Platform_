# courses/management/commands/createsampledata.py
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Create sample instructor and two courses'

    def handle(self, *args, **options):
        User = get_user_model()
        user, created = User.objects.get_or_create(username='instructor', defaults={'email':'instructor@example.com'})
        if created:
            user.set_password('password123')
            user.save()
            self.stdout.write('Created instructor user (password: password123)')
        from courses.models import Course
        if Course.objects.count() == 0:
            Course.objects.create(title='Web Development Bootcamp', description='HTML, CSS, JS projects', instructor=user, price=9.99)
            Course.objects.create(title='Python for Beginners', description='Learn Python from scratch', instructor=user, price=7.99)
            self.stdout.write('Created 2 sample courses')
        else:
            self.stdout.write('Courses already exist')
