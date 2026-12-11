from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.db import transaction

from accounts.decorators import role_required
from accounts.models import User, UserType
from courses.models import Course

from .models import Application
from .forms import RegistrationAccountForm, ApplicationDetailsForm, ApplicationAdminForm


# registration

def register(request):
    # step 1: user name and password, step 2: application details, step 3 is the success page
    step = request.session.get('reg_step', 1)
    if step == 2 and not request.session.get('reg_username'):
        step = 1

    no_courses = not Course.objects.exists()
    account_form = RegistrationAccountForm(initial={'username': request.session.get('reg_username', '')})
    details_form = ApplicationDetailsForm()

    if request.method == 'POST':
        action = request.POST.get('action')

        if step == 1 and action == 'next':
            account_form = RegistrationAccountForm(request.POST)
            if account_form.is_valid():
                request.session['reg_username'] = account_form.cleaned_data['username']
                # the plain password is never kept in the session
                request.session['reg_password'] = make_password(account_form.cleaned_data['password'])
                request.session['reg_step'] = 2
                return redirect('register')

        elif step == 2 and action == 'previous':
            request.session['reg_step'] = 1
            return redirect('register')

        elif step == 2 and action == 'final':
            details_form = ApplicationDetailsForm(request.POST, request.FILES)
            if not no_courses and details_form.is_valid():
                username = request.session['reg_username']
                if User.objects.filter(username__iexact=username).exists():
                    request.session['reg_step'] = 1
                    messages.error(request, 'That user name was just taken. Please choose another one.')
                    return redirect('register')
                with transaction.atomic():
                    user = User.objects.create(
                        username=username,
                        password=request.session['reg_password'],
                        usertype=UserType.objects.get_or_create(usertypename='Applicant')[0],
                        approval=False,  # the admin approves new registrations
                    )
                    application = details_form.save(commit=False)
                    application.user = user
                    application.save()
                for key in ('reg_username', 'reg_password'):
                    request.session.pop(key, None)
                request.session['reg_step'] = 1
                request.session['reg_registered'] = username
                return redirect('register_success')

    return render(request, 'registration.html', {
        'step': step,
        'account_form': account_form,
        'form': details_form,
        'no_courses': no_courses,
    })


def register_success(request):
    username = request.session.pop('reg_registered', None)
    if not username:
        return redirect('register')
    return render(request, 'registration.html', {'step': 3, 'registered_username': username})


# application page for the admin

@role_required('Admin')
def application_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(Application, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = ApplicationAdminForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application saved.')
            return redirect('application_list')
    else:
        form = ApplicationAdminForm(instance=instance)

    return render(request, 'applicants/application_list.html', {
        'form': form,
        'applications': Application.objects.select_related('user').order_by('applicantid'),
        'editing': instance,
    })


@role_required('Admin')
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk)
    application.delete()
    messages.success(request, 'Application deleted.')
    return redirect('application_list')
