from django.test import TestCase

from accounts.models import User
from courses.models import Course
from .models import Application
from .testdata import make_course, make_user

DETAILS = {
    'action': 'final', 'applicantname': 'New Student', 'address': 'House 1', 'pincode': '682010',
    'placeofbirth': 'Kochi', 'taluk': 'Kochi', 'district': 'Ernakulam', 'state': 'Kerala',
    'country': 'India', 'email': 'new@example.com', 'mobileno': '9876543210',
    'dateofbirth': '2005-04-01', 'gender': 'Female', 'religion': 'Hindu', 'community': 'General',
    'martialstatus': 'Single', 'nameoffather': 'F', 'nameofmother': 'M',
    'occupationoffather': 'Driver', 'annualincome': '120000', 'nameofschool': 'Govt HSS',
    'totalmarksscored': '540', 'percentage': '90.5',
}


class RegistrationTests(TestCase):
    def setUp(self):
        self.course = make_course('BCA')

    def start(self, username='newbie'):
        return self.client.post('/register/', {'action': 'next', 'username': username,
                                               'password': 'abc12345', 'confirm_password': 'abc12345'})

    def finish(self):
        data = dict(DETAILS)
        for key in ('firstoption', 'secondoption', 'thirdoption'):
            data[key] = self.course.pk
        return self.client.post('/register/', data)

    def test_full_registration(self):
        self.start()
        r = self.finish()
        self.assertRedirects(r, '/register/success/')
        user = User.objects.get(username='newbie')
        self.assertFalse(user.approval)
        self.assertEqual(user.usertype.usertypename, 'Applicant')
        self.assertEqual(Application.objects.get(user=user).applicantname, 'New Student')

    def test_user_name_must_be_new(self):
        make_user('taken', 'Applicant')
        r = self.start('TAKEN')
        self.assertContains(r, 'Duplicate User Name')

    def test_passwords_must_match(self):
        r = self.client.post('/register/', {'action': 'next', 'username': 'x1',
                                            'password': 'abc12345', 'confirm_password': 'other'})
        self.assertContains(r, 'must match')

    def test_nothing_is_saved_when_details_are_wrong(self):
        self.start()
        data = dict(DETAILS, percentage='150', firstoption=self.course.pk,
                    secondoption=self.course.pk, thirdoption=self.course.pk)
        self.client.post('/register/', data)
        self.assertFalse(User.objects.filter(username='newbie').exists())

    def test_registration_needs_courses(self):
        Course.objects.all().delete()
        self.start()
        r = self.client.get('/register/')
        self.assertContains(r, 'No courses are available yet')
