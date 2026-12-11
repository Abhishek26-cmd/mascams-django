from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required
from courses.models import Course
from .forms import AllotmentForm
from .models import Allotment
from .services import give_seat, take_seat

STAFF = ('Admin', 'Principal', 'Office')
STATUSES = ('ALLOTED', 'JOINED', 'EXCLUDED')


def pick_course(request, courses):
    # the first course is the default
    wanted = request.GET.get('course')
    for course in courses:
        if str(course.pk) == wanted:
            return course
    return courses[0] if courses else None


def course_rows(course, status=None):
    if course is None:
        return []
    rows = Allotment.objects.filter(course=course).select_related('applicant', 'course')
    if status:
        rows = rows.filter(status=status)
    return rows.order_by('-applicant__percentage', 'allotmentid')


def show_report(request, title, with_status, fixed_status=None):
    courses = list(Course.objects.order_by('courseid'))
    course = pick_course(request, courses)

    status = fixed_status
    if with_status:
        status = request.GET.get('status')
        if status not in STATUSES:
            status = STATUSES[0]

    return render(request, 'allotments/report.html', {
        'title': title,
        'courses': courses,
        'course': course,
        'with_status': with_status,
        'status': status,
        'statuses': STATUSES,
        'rows': course_rows(course, status),
    })


@role_required(*STAFF)
def rank_table(request):
    return show_report(request, 'Allotment List', with_status=False)


@role_required(*STAFF)
def join_report(request):
    return show_report(request, 'Joining List', with_status=False, fixed_status='JOINED')


@role_required(*STAFF)
def status_report(request):
    return show_report(request, 'Status-Wise List', with_status=True)


@role_required(*STAFF)
def join_page(request):
    edit_id = request.GET.get('edit')
    item = get_object_or_404(Allotment, pk=edit_id) if edit_id else None
    old_holds = bool(item) and item.status != 'EXCLUDED'

    if request.method == 'POST' and item:
        form = AllotmentForm(request.POST, instance=item)
    else:
        form = AllotmentForm(instance=item)
    # only status, joining date and remarks can be changed here
    for name in ('dateofallotment', 'applicant', 'course'):
        form.fields[name].disabled = True

    if request.method == 'POST' and item and form.is_valid():
        holds = form.cleaned_data['status'] != 'EXCLUDED'
        with transaction.atomic():
            if holds and not old_holds and not take_seat(item.course_id):
                form.add_error('status', 'No management seats are left in this course.')
            else:
                if old_holds and not holds:
                    give_seat(item.course_id)
                form.save()
                messages.success(request, 'Joining details saved.')
                return redirect('join_page')

    rows = (Allotment.objects.select_related('applicant', 'course')
            .order_by('course_id', '-applicant__percentage'))
    return render(request, 'allotments/join_page.html', {
        'form': form,
        'allotments': rows,
        'editing': item,
    })
