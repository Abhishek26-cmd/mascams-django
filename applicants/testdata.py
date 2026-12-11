import datetime

from django.contrib.auth.hashers import make_password

from accounts.models import User, UserType
from courses.models import College, Course, Department
from .models import Application


def make_types():
    return {name: UserType.objects.get_or_create(usertypename=name)[0]
            for name in ('Admin', 'Applicant', 'Principal', 'Office')}


def make_user(name, role, password='pass1234', approved=True):
    kind = UserType.objects.get_or_create(usertypename=role)[0]
    return User.objects.create(username=name, password=make_password(password),
                               usertype=kind, approval=approved)


def make_course(name, seats=2):
    college = College.objects.get_or_create(
        collegename='Test College',
        defaults={'address': 'a', 'affiliationnumber': '1', 'phonenumber': '1'})[0]
    dept = Department.objects.get_or_create(departmentname='Test Dept', college=college)[0]
    return Course.objects.create(coursename=name, department=dept, noofseats=60,
                                 managementseats=seats, vipseats=0)


def make_application(name, percentage, first, second=None, third=None):
    user = make_user(name, 'Applicant')
    return Application.objects.create(
        user=user, applicantname=name, address='Some Street', pincode='682010',
        email=name + '@example.com', mobileno='9876543210',
        dateofbirth=datetime.date(2005, 1, 1), gender='Male', placeofbirth='Kochi',
        country='India', state='Kerala', religion='Hindu', community='General',
        martialstatus='Single', taluk='Kochi', district='Ernakulam',
        nameoffather='Father', nameofmother='Mother', occupationoffather='Driver',
        annualincome=100000, nameofschool='Some School', totalmarksscored=500,
        percentage=percentage, firstoption=first, secondoption=second, thirdoption=third,
    )


def login_as(client, user):
    session = client.session
    session['userid'] = user.userid
    session['username'] = user.username
    session['usertypename'] = user.usertype.usertypename
    session.save()
