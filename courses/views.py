from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required

from .models import College, Department, Course
from .forms import CollegeForm, DepartmentForm, CourseForm


# college

@role_required('Admin')
def college_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(College, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = CollegeForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'College saved.')
            return redirect('college_list')
    else:
        form = CollegeForm(instance=instance)

    return render(request, 'courses/college_list.html', {
        'form': form,
        'colleges': College.objects.all(),
        'editing': instance,
    })


@role_required('Admin')
def college_delete(request, pk):
    college = get_object_or_404(College, pk=pk)
    college.delete()
    messages.success(request, 'College deleted.')
    return redirect('college_list')


# department

@role_required('Admin')
def department_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(Department, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department saved.')
            return redirect('department_list')
    else:
        form = DepartmentForm(instance=instance)

    return render(request, 'courses/department_list.html', {
        'form': form,
        'departments': Department.objects.select_related('college').all(),
        'editing': instance,
    })


@role_required('Admin')
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    department.delete()
    messages.success(request, 'Department deleted.')
    return redirect('department_list')


# course

@role_required('Admin')
def course_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(Course, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course saved.')
            return redirect('course_list')
    else:
        form = CourseForm(instance=instance)

    return render(request, 'courses/course_list.html', {
        'form': form,
        'courses': Course.objects.select_related('department').all(),
        'editing': instance,
    })


@role_required('Admin')
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    course.delete()
    messages.success(request, 'Course deleted.')
    return redirect('course_list')
