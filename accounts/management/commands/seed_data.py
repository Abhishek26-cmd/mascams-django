from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand

from accounts.models import User, UserType
from courses.models import College, Course, Department


class Command(BaseCommand):
    help = 'adds the user types, an admin login, the college, its departments and courses'

    def handle(self, *args, **options):
        types = {}
        for name in ('Admin', 'Applicant', 'Principal', 'Office'):
            types[name] = UserType.objects.get_or_create(usertypename=name)[0]

        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'password': make_password('admin123'),
                'usertype': types['Admin'],
                'approval': True,
            },
        )
        if created:
            self.stdout.write('admin login created: admin / admin123')

        college = College.objects.get_or_create(
            collegename='Siena College Of Professional Studies',
            defaults={'address': 'Edakochi', 'affiliationnumber': 'P0296', 'phonenumber': '04843456666'},
        )[0]

        # course name -> department name
        layout = {
            'BSc.IT': 'Computer Science',
            'BCA': 'Computer Science',
            'BA': 'English',
            'BBA': 'Management',
            'B.com': 'Commerce',
        }
        departments = {}
        for dept_name in dict.fromkeys(layout.values()):
            departments[dept_name] = Department.objects.get_or_create(
                departmentname=dept_name, college=college)[0]

        for course_name, dept_name in layout.items():
            Course.objects.get_or_create(
                coursename=course_name,
                department=departments[dept_name],
                defaults={'noofseats': 60, 'managementseats': 28, 'vipseats': 2},
            )

        self.stdout.write(self.style.SUCCESS('seed data is in place'))
