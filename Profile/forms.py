from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django import forms
from .models import Customuser, Address

class CustomuserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, max_length=30)
    username = forms.CharField(required=True, max_length=30)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = Customuser
        fields = ("email", "username", "first_name", "last_name", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user

class CustomuserChangeForm(UserChangeForm):
    class Meta:
        model = Customuser
        fields = ("bio", "phone_number", "avatar", "username", "email", "first_name", "last_name")

class LoginForm(forms.Form):
    username = forms.CharField(
        label="Юзернейм",
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"class":"form-control"})
    )



class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['city', 'street', 'number', 'default']
        widgets = {
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'street': forms.TextInput(attrs={'class': 'form-control'}),
            'number': forms.NumberInput(attrs={'class': 'form-control'}),
            'default': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }