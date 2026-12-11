import datetime

from django.test import TestCase

from applicants.testdata import make_application, make_course
from courses.models import Course
from .models import Allotment
from .services import clear_allotments, run_allotment

TODAY = datetime.date.today()


def results():
    return {a.applicant.applicantname: a.course.coursename
            for a in Allotment.objects.select_related('applicant', 'course')}


def seats(course):
    return Course.objects.get(pk=course.pk).managementseats


class AllotmentTests(TestCase):
    def setUp(self):
        self.a = make_course('A', seats=2)
        self.b = make_course('B', seats=1)
        self.c = make_course('C', seats=1)

    def test_higher_percentage_gets_the_seat(self):
        make_application('low', 60, self.a)
        make_application('high', 90, self.a)
        make_application('mid', 75, self.a)
        run_allotment(TODAY, None, '')
        self.assertEqual(results(), {'high': 'A', 'mid': 'A'})
        self.assertEqual(seats(self.a), 0)

    def test_falls_back_to_next_choice(self):
        make_application('one', 90, self.b, self.c)
        make_application('two', 80, self.b, self.c)
        run_allotment(TODAY, None, '')
        self.assertEqual(results(), {'one': 'B', 'two': 'C'})

    def test_running_twice_changes_nothing(self):
        make_application('one', 90, self.a)
        run_allotment(TODAY, None, '')
        self.assertEqual(run_allotment(TODAY, None, ''), 0)
        self.assertEqual(Allotment.objects.count(), 1)

    def test_tie_goes_to_first_choices_first(self):
        # same percentage: nobody should lose a first choice to somebody's second choice
        make_application('p1', 75, self.b, self.c)
        make_application('p2', 75, self.c)
        run_allotment(TODAY, None, '')
        self.assertEqual(results(), {'p1': 'B', 'p2': 'C'})

    def test_removing_all_gives_the_seats_back(self):
        make_application('one', 90, self.a)
        make_application('two', 80, self.b)
        run_allotment(TODAY, None, '')
        clear_allotments()
        self.assertEqual((seats(self.a), seats(self.b)), (2, 1))
        self.assertEqual(Allotment.objects.count(), 0)
