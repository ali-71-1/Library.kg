from django import forms
from django.contrib.auth.forms import UserCreationForm
from users.models import CustomUser

GENDER = (
        ('М', 'М'),
        ('Ж', 'Ж'),
    )
class CustomRegisterForm(UserCreationForm):
    photo = forms.ImageField(required=True)
    gender = forms.ChoiceField(choices=GENDER, required=True)
    phone = forms.CharField(max_length=20, required=True, initial='+996')
    bio = forms.CharField(max_length=300, required=True)

    class Meta:
        model = CustomUser
        fields = (
            'username',
            'password1',
            'password2',
            'first_name',
            'last_name',
            'email',
            'phone',
            'photo',
            'bio',
            'gender'

        )
        def save(self, commit=True):
            user = super(CustomRegisterForm, self).save(commit=False)
            if commit:
                user.save()
            return user