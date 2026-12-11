from django import forms
from django.contrib.auth.hashers import make_password

from .models import User, UserType


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'})
    )
    password = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )


class UserTypeForm(forms.ModelForm):
    class Meta:
        model = UserType
        fields = ['usertypename']
        widgets = {
            'usertypename': forms.TextInput(attrs={'class': 'form-control'}),
        }


class UserForm(forms.ModelForm):
    # password is saved hashed, an empty box while editing keeps the old one
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control'}, render_value=False),
    )

    class Meta:
        model = User
        fields = ['username', 'password', 'usertype', 'approval']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'usertype': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not password and not self.instance.pk:
            raise forms.ValidationError('This field is required.')
        return password

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.password = make_password(password)
        elif self.instance.pk:
            user.password = User.objects.get(pk=self.instance.pk).password
        if commit:
            user.save()
        return user
