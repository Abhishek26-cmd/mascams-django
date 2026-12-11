from django.db import transaction
from django.db.models import F

from applicants.models import Application
from courses.models import Course
from .models import Allotment


def take_seat(course_id):
    # one management seat out of the course, False if none are left
    changed = Course.objects.filter(pk=course_id, managementseats__gt=0).update(
        managementseats=F('managementseats') - 1)
    return changed == 1


def give_seat(course_id):
    Course.objects.filter(pk=course_id).update(managementseats=F('managementseats') + 1)


def run_allotment(allot_date, join_date, remarks):
    # every applicant without an allotment gets the best course that still has a seat
    done = set(Allotment.objects.values_list('applicant_id', flat=True))

    # one row per (applicant, choice), highest percentage first
    rows = []
    for app in Application.objects.all():
        choices = (app.firstoption_id, app.secondoption_id, app.thirdoption_id)
        for number, course_id in enumerate(choices, start=1):
            if course_id:
                rows.append((-app.percentage, number, app.pk, course_id))
    rows.sort()

    given = 0
    with transaction.atomic():
        for _, number, app_id, course_id in rows:
            if app_id in done:
                continue
            if not take_seat(course_id):
                continue
            Allotment.objects.create(
                dateofallotment=allot_date,
                applicant_id=app_id,
                course_id=course_id,
                status='ALLOTED',
                dateofjoin=join_date,
                remarks=remarks,
            )
            done.add(app_id)
            given += 1
    return given


def clear_allotments():
    with transaction.atomic():
        for item in Allotment.objects.exclude(status='EXCLUDED'):
            give_seat(item.course_id)
        removed = Allotment.objects.all().delete()[0]
    return removed
