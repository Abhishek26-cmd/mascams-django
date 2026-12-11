from django import forms
from .models import College, Department, Course


BOOTSTRAP_ATTRS = {'class': 'form-control'}


class CollegeForm(forms.ModelForm):
    class Meta:
        model = College
        fields = ['collegename', 'address', 'affiliationnumber', 'phonenumber']
        widgets = {
            'collegename': forms.TextInput(attrs=BOOTSTRAP_ATTRS),
            'address': forms.Textarea(attrs={**BOOTSTRAP_ATTRS, 'rows': 3}),
            'affiliationnumber': forms.TextInput(attrs=BOOTSTRAP_ATTRS),
            'phonenumber': forms.TextInput(attrs=BOOTSTRAP_ATTRS),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['departmentname', 'college']
        widgets = {
            'departmentname': forms.TextInput(attrs=BOOTSTRAP_ATTRS),
            'college': forms.Select(attrs=BOOTSTRAP_ATTRS),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['coursename', 'department', 'noofseats', 'managementseats', 'vipseats']
        widgets = {
            'coursename': forms.TextInput(attrs=BOOTSTRAP_ATTRS),
            'department': forms.Select(attrs=BOOTSTRAP_ATTRS),
            'noofseats': forms.NumberInput(attrs=BOOTSTRAP_ATTRS),
            'managementseats': forms.NumberInput(attrs=BOOTSTRAP_ATTRS),
            'vipseats': forms.NumberInput(attrs=BOOTSTRAP_ATTRS),
        }
