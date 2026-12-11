from django.test import TestCase

from applicants.testdata import login_as, make_user


class LoginTests(TestCase):
    def setUp(self):
        self.admin = make_user('boss', 'Admin')
        self.student = make_user('stu', 'Applicant')
        make_user('waiting', 'Applicant', approved=False)

    def test_wrong_password(self):
        r = self.client.post('/accounts/login/', {'username': 'boss', 'password': 'nope'})
        self.assertContains(r, 'Invalid username or password')

    def test_unapproved_user_cannot_log_in(self):
        r = self.client.post('/accounts/login/', {'username': 'waiting', 'password': 'pass1234'})
        self.assertContains(r, 'pending approval')

    def test_admin_lands_on_staff_dashboard(self):
        r = self.client.post('/accounts/login/', {'username': 'boss', 'password': 'pass1234'})
        self.assertRedirects(r, '/dashboard/staff/')

    def test_applicant_lands_on_own_dashboard(self):
        r = self.client.post('/accounts/login/', {'username': 'stu', 'password': 'pass1234'})
        self.assertRedirects(r, '/dashboard/applicant/')

    def test_applicant_cannot_open_admin_pages(self):
        login_as(self.client, self.student)
        for url in ('/courses/college/', '/allotment/', '/accounts/user/', '/dashboard/staff/'):
            self.assertEqual(self.client.get(url).status_code, 302, url)

    def test_staff_cannot_open_applicant_pages(self):
        login_as(self.client, self.admin)
        self.assertEqual(self.client.get('/dashboard/applicant/').status_code, 302)

    def test_logged_out_visitor_is_sent_to_login(self):
        self.assertEqual(self.client.get('/allotment/rank/').status_code, 302)


class UserPageTests(TestCase):
    def setUp(self):
        self.admin = make_user('boss', 'Admin')
        login_as(self.client, self.admin)

    def test_new_user_password_is_hashed(self):
        kind = self.admin.usertype.pk
        self.client.post('/accounts/user/', {'username': 'fresh', 'password': 'secret99',
                                             'usertype': kind, 'approval': 'on'})
        from accounts.models import User
        saved = User.objects.get(username='fresh')
        self.assertNotEqual(saved.password, 'secret99')

    def test_cannot_delete_own_account(self):
        self.client.post('/accounts/user/%d/delete/' % self.admin.pk)
        from accounts.models import User
        self.assertTrue(User.objects.filter(pk=self.admin.pk).exists())
