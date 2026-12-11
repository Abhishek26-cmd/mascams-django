import datetime

from django import forms

from applicants.models import Application
from courses.models import Course
from .models import Allotment


def date_box():
    return forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}, format='%Y-%m-%d')


class AllotmentForm(forms.ModelForm):
    class Meta:
        model = Allotment
        fields = ['dateofallotment', 'applicant', 'course', 'status', 'dateofjoin', 'remarks']
        widgets = {
            'dateofallotment': date_box(),
            'applicant': forms.Select(attrs={'class': 'form-control'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'dateofjoin': date_box(),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['dateofallotment'].initial = datetime.date.today

        applicant = self.fields['applicant']
        applicant.queryset = Application.objects.order_by('applicantid')
        applicant.empty_label = None
        applicant.label_from_instance = lambda a: f'{a.applicantid} of Applicant {a.applicantname}({a.percentage})'

        course = self.fields['course']
        course.queryset = Course.objects.order_by('courseid')
        course.empty_label = None

        self.fields['status'].choices = [(code, code) for code, _ in Allotment.STATUS_CHOICES]


class BatchForm(forms.Form):
    # only the fields the "Allotment" button needs
    dateofallotment = forms.DateField(label='Date of Allotment')
    dateofjoin = forms.DateField(required=False, label='Date of Joining')
    remarks = forms.CharField(required=False)
