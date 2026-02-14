from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignUPForm(UserCreationForm):
      username = forms.CharField(
        max_length = 30,
        min_length =1,
        required =True,
        widget = forms.TextInput(
            attrs ={
                "placeholder": "Username",
                "class": "form-control"
            }
        )
    )
    email = forms.EmailField(
        max_length =254,
        min_length =1,
        required = True,
        widget = forms.EmailInput(
            attrs ={
                "placeholder":"Email",
                "class":"form-control"
            }
        )
    )
    dob =forms.Charfield(
        widget = forms.DateInput(
            attrs ={
                "type":"date",
                "placeholder":"yyyy-mm-dd",
                "class":"form-control"
            }
        )
    )
    GENDER_CHOICES=(
        ('M','Male'),
        ('F','Female')
    )
    gender = forrms.ChoiceField(
        choices =GENDER_CHOICES,
        initial ='M'
    )

    class Meta:
        model=User
        fields =('username','email','dob','gender')