from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password

from .decorators import role_required
from .models import User, UserType
from .forms import LoginForm, UserTypeForm, UserForm


STAFF_ROLES = ('Admin', 'Principal', 'Office')


def login_view(request):
    # staff go to the staff dashboard, applicants to their own page
    form = LoginForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']

        try:
            user = User.objects.select_related('usertype').get(username=username)
        except User.DoesNotExist:
            user = None

        if user is None or not check_password(password, user.password):
            messages.error(request, 'Invalid username or password.')
        elif not user.approval:
            messages.error(request, 'Your account is pending approval.')
        else:
            # remember who logged in
            request.session['userid'] = user.userid
            request.session['username'] = user.username
            request.session['usertypeid'] = user.usertype.usertypeid
            request.session['usertypename'] = user.usertype.usertypename

            if user.usertype.usertypename in STAFF_ROLES:
                return redirect('staff_dashboard')
            elif user.usertype.usertypename == 'Applicant':
                return redirect('applicant_dashboard')
            else:
                messages.error(request, 'Unrecognized account type.')

    return render(request, 'home.html', {'form': form})


def logout_view(request):
    request.session.flush()
    messages.success(request, 'You have been logged out.')
    return redirect('login')


# user types

@role_required('Admin')
def usertype_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(UserType, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = UserTypeForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'User type saved.')
            return redirect('usertype_list')
    else:
        form = UserTypeForm(instance=instance)

    return render(request, 'accounts/usertype_list.html', {
        'form': form,
        'usertypes': UserType.objects.all().order_by('usertypeid'),
        'editing': instance,
    })


@role_required('Admin')
def usertype_delete(request, pk):
    usertype = get_object_or_404(UserType, pk=pk)
    if usertype.user_set.exists():
        # deleting it would also delete all the users of this type
        messages.error(request, 'This user type is in use by existing users, so it cannot be deleted.')
    else:
        usertype.delete()
        messages.success(request, 'User type deleted.')
    return redirect('usertype_list')


# users

@role_required('Admin')
def user_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(User, pk=edit_id) if edit_id else None
    is_self = bool(instance) and instance.userid == request.session.get('userid')

    if request.method == 'POST':
        form = UserForm(request.POST, instance=instance)
        if form.is_valid():
            if is_self and (not form.cleaned_data['approval']
                            or form.cleaned_data['usertype'].usertypename != 'Admin'):
                messages.error(request, 'You cannot remove approval or the Admin type from the account you are logged in with.')
            else:
                form.save()
                messages.success(request, 'User saved.')
                return redirect('user_list')
    else:
        form = UserForm(instance=instance)

    return render(request, 'accounts/user_list.html', {
        'form': form,
        'users': User.objects.select_related('usertype').order_by('userid'),
        'editing': instance,
    })


@role_required('Admin')
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if user.userid == request.session.get('userid'):
        messages.error(request, 'You cannot delete the account you are logged in with.')
    elif user.application_set.exists():
        messages.error(request, 'This user has an application, so it cannot be deleted.')
    else:
        user.delete()
        messages.success(request, 'User deleted.')
    return redirect('user_list')
