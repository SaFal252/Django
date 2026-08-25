from django import forms
from .models import student, Teacher, Book, HR
from django.contrib.auth.forms import UserCreationForm

class HRform(forms.ModelForm):
    class Meta:
        model = HR
        fields= "__all__"

class playerform(forms.Form):
    name = forms.CharField(max_length=100)
    position = forms.CharField(max_length=100)
    age = forms.IntegerField() 

class UserRegistrationForm(forms.Form):
    username = forms.CharField(max_length=100)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data