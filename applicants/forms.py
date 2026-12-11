import re
from django import forms

from accounts.models import User
from courses.models import Course
from .models import Application


def _text(**extra):
    return forms.TextInput(attrs={'class': 'form-control', **extra})


def _date():
    return forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}, format='%Y-%m-%d')


class RegistrationAccountForm(forms.Form):
    # first step of the registration
    username = forms.CharField(
        max_length=50, label='User Name',
        error_messages={'required': 'User Name is required.'},
        widget=_text(),
    )
    password = forms.CharField(
        label='Password', max_length=128,
        error_messages={'required': 'Password is required.'},
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
    )
    confirm_password = forms.CharField(
        label='Confirm Password', max_length=128,
        error_messages={'required': 'Confirm Password is required.'},
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
    )

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if not username or User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError('Duplicate User Name or Empty (Select a new Username)')
        return username

    def clean(self):
        cleaned = super().clean()
        p1, p2 = cleaned.get('password'), cleaned.get('confirm_password')
        if p1 and p2 and p1 != p2:
            self.add_error('confirm_password', 'The Password and Confirmation Password must match.')
        return cleaned


class ApplicationDetailsForm(forms.ModelForm):
    # used by the registration page and by the admin application page
    gender = forms.ChoiceField(
        choices=Application.GENDER_CHOICES, initial='Male',
        widget=forms.RadioSelect,
    )
    percentage = forms.DecimalField(
        max_digits=5, decimal_places=2, min_value=0, max_value=100,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0, 'max': 100}),
    )

    class Meta:
        model = Application
        fields = [
            'applicantname', 'address', 'pincode', 'placeofbirth', 'taluk', 'district',
            'state', 'country', 'email', 'mobileno', 'dateofbirth', 'gender',
            'religion', 'community', 'martialstatus', 'nameoffather', 'nameofmother',
            'occupationoffather', 'annualincome', 'nameofschool', 'totalmarksscored',
            'percentage', 'firstoption', 'secondoption', 'thirdoption', 'photo', 'signature',
        ]
        widgets = {
            'applicantname': _text(),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'pincode': _text(),
            'placeofbirth': _text(),
            'taluk': _text(),
            'district': _text(),
            'state': _text(),
            'country': _text(),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'mobileno': forms.TextInput(attrs={'class': 'form-control', 'type': 'tel'}),
            'dateofbirth': _date(),
            'religion': forms.Select(attrs={'class': 'form-control'}),
            'community': forms.Select(attrs={'class': 'form-control'}),
            'martialstatus': forms.Select(attrs={'class': 'form-control'}),
            'nameoffather': _text(),
            'nameofmother': _text(),
            'occupationoffather': _text(),
            'annualincome': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'nameofschool': _text(),
            'totalmarksscored': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'firstoption': forms.Select(attrs={'class': 'form-control'}),
            'secondoption': forms.Select(attrs={'class': 'form-control'}),
            'thirdoption': forms.Select(attrs={'class': 'form-control'}),
            'photo': forms.FileInput(attrs={'accept': 'image/*'}),
            'signature': forms.FileInput(attrs={'accept': 'image/*'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # these drop-downs never show a blank choice
        for name, choices, default in (
            ('religion', Application.RELIGION_CHOICES, 'Christian'),
            ('community', Application.COMMUNITY_CHOICES, 'General'),
            ('martialstatus', Application.MARITAL_CHOICES, 'Single'),
        ):
            self.fields[name].choices = list(choices)
            self.fields[name].initial = default
        for name in ('firstoption', 'secondoption', 'thirdoption'):
            self.fields[name].required = True
            self.fields[name].empty_label = None
            self.fields[name].queryset = Course.objects.order_by('courseid')

    def clean_mobileno(self):
        mobile = self.cleaned_data['mobileno'].strip()
        if not re.fullmatch(r'\+?\d[\d\s-]{6,14}', mobile):
            raise forms.ValidationError('Enter a valid mobile number.')
        return mobile

    def clean_pincode(self):
        pincode = self.cleaned_data['pincode'].strip()
        if not pincode.isdigit():
            raise forms.ValidationError('Pincode must contain digits only.')
        return pincode


class ApplicationAdminForm(ApplicationDetailsForm):
    # admin version, adds the user and the eligibility check
    user = forms.ModelChoiceField(
        queryset=User.objects.none(), label='User Name', empty_label=None,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    eligible = forms.BooleanField(required=False)
    verificationdate = forms.DateField(required=False, widget=_date())
    remarks = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
    )

    class Meta(ApplicationDetailsForm.Meta):
        fields = ApplicationDetailsForm.Meta.fields + ['user', 'eligible', 'verificationdate', 'remarks']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user'].queryset = User.objects.filter(
            usertype__usertypename='Applicant').order_by('username')
