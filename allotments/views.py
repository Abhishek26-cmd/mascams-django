from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required
from .forms import AllotmentForm, BatchForm
from .models import Allotment
from .services import clear_allotments, give_seat, run_allotment, take_seat


@role_required('Admin')
def allotment_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(Allotment, pk=edit_id) if edit_id else None
    # remember what the record held before the form touches it
    old_course = instance.course_id if instance else None
    old_holds = bool(instance) and instance.status != 'EXCLUDED'

    if request.method == 'POST':
        form = AllotmentForm(request.POST, instance=instance)
        if form.is_valid():
            item = form.save(commit=False)
            holds = item.status != 'EXCLUDED'
            others = Allotment.objects.filter(applicant=item.applicant)
            if instance:
                others = others.exclude(pk=instance.pk)

            if others.exists():
                form.add_error('applicant', 'This applicant already has an allotment.')
            elif _save(item, instance, old_course, old_holds, holds):
                messages.success(request, 'Allotment saved.')
                return redirect('allotment_list')
            else:
                form.add_error('course', 'No management seats are left in this course.')
    else:
        form = AllotmentForm(instance=instance)

    rows = (Allotment.objects.select_related('applicant', 'course')
            .order_by('course_id', '-applicant__percentage'))
    return render(request, 'allotments/allotment_list.html', {
        'form': form,
        'allotments': rows,
        'editing': instance,
    })


def _save(item, instance, old_course, old_holds, holds):
    # keeps the course seat count in step with the allotment, False if no seat is free
    with transaction.atomic():
        if instance is None:
            if holds and not take_seat(item.course_id):
                return False
        elif old_course != item.course_id or old_holds != holds:
            if holds and not take_seat(item.course_id):
                return False
            if old_holds:
                give_seat(old_course)
        item.save()
    return True


@role_required('Admin')
def allotment_delete(request, pk):
    item = get_object_or_404(Allotment, pk=pk)
    with transaction.atomic():
        if item.status != 'EXCLUDED':
            give_seat(item.course_id)
        item.delete()
    messages.success(request, 'Allotment deleted.')
    return redirect('allotment_list')


@role_required('Admin')
def allotment_run(request):
    if request.method != 'POST':
        return redirect('allotment_list')
    form = BatchForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'Enter a valid Date of Allotment (and Date of Joining if you use it) first.')
        return redirect('allotment_list')
    data = form.cleaned_data
    count = run_allotment(data['dateofallotment'], data['dateofjoin'], data['remarks'])
    if count:
        messages.success(request, f'Allotment done: {count} applicant(s) got a course.')
    else:
        messages.info(request, 'Nothing new to allot. Everyone is either allotted already or their courses are full.')
    return redirect('allotment_list')


@role_required('Admin')
def allotment_clear(request):
    if request.method == 'POST':
        removed = clear_allotments()
        messages.success(request, f'{removed} allotment(s) removed and their seats given back.')
    return redirect('allotment_list')
