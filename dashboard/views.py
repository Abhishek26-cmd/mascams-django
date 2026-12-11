from django.db.models import Sum
from django.shortcuts import render

from accounts.decorators import role_required
from accounts.forms import LoginForm
from allotments.models import Allotment
from applicants.forms import ApplicationAdminForm
from applicants.models import Application
from courses.models import Course
from notificationsystem.models import Notification


def home(request):
    return render(request, 'home.html', {'form': LoginForm()})


@role_required('Admin', 'Principal', 'Office')
def staff_dashboard(request):
    seats = Course.objects.aggregate(mgmt=Sum('managementseats'), vip=Sum('vipseats'))
    counts = {
        'alloted': Allotment.objects.filter(status='ALLOTED').count(),
        'joined': Allotment.objects.filter(status='JOINED').count(),
        'excluded': Allotment.objects.filter(status='EXCLUDED').count(),
    }
    return render(request, 'dashboard/staff_dashboard.html', {
        'management_seats': seats['mgmt'] or 0,
        'vip_seats': seats['vip'] or 0,
        'total_joined': counts['joined'],
        'latest_notification': Notification.objects.first(),
        'recent_applications': Application.objects.order_by('-applicantid')[:6],
        'courses': Course.objects.select_related('department').order_by('coursename'),
        'allotment_counts': counts,
    })


def my_application(request):
    # an applicant only ever sees their own record
    return Application.objects.filter(user_id=request.session['userid']).first()


@role_required('Applicant')
def applicant_dashboard(request):
    application = my_application(request)
    form = None
    if application:
        form = ApplicationAdminForm(instance=application)
        for field in form.fields.values():
            field.disabled = True
    return render(request, 'dashboard/applicant_dashboard.html', {
        'application': application,
        'form': form,
    })


@role_required('Applicant')
def allotment_slip(request):
    application = my_application(request)
    allotment = None
    if application:
        allotment = (Allotment.objects.filter(applicant=application)
                     .select_related('course').order_by('-allotmentid').first())
    return render(request, 'dashboard/allotment_slip.html', {
        'application': application,
        'allotment': allotment,
    })
