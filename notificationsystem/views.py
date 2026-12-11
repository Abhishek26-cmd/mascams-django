from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required

from .models import Notification
from .forms import NotificationForm


@role_required('Admin')
def notification_list(request):
    edit_id = request.GET.get('edit')
    instance = get_object_or_404(Notification, pk=edit_id) if edit_id else None

    if request.method == 'POST':
        form = NotificationForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Notification saved.')
            return redirect('notification_list')
    else:
        form = NotificationForm(instance=instance)

    return render(request, 'notificationsystem/notification_list.html', {
        'form': form,
        'notifications': Notification.objects.all(),
        'editing': instance,
    })


@role_required('Admin')
def notification_delete(request, pk):
    notification = get_object_or_404(Notification, pk=pk)
    notification.delete()
    messages.success(request, 'Notification deleted.')
    return redirect('notification_list')
