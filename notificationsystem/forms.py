from django import forms
from .models import Notification


def _date():
    return forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}, format='%Y-%m-%d')


class NotificationForm(forms.ModelForm):
    class Meta:
        model = Notification
        fields = [
            'notificationdesc', 'dateofapply', 'lastdate',
            'dateoffirstallotment', 'dateofsecondallotment',
            'dateofthirdallotment', 'closingdate', 'remarks',
        ]
        widgets = {
            'notificationdesc': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'dateofapply': _date(),
            'lastdate': _date(),
            'dateoffirstallotment': _date(),
            'dateofsecondallotment': _date(),
            'dateofthirdallotment': _date(),
            'closingdate': _date(),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
