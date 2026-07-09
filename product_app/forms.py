from django import forms
from product_app.models import *
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    class Meta:
        model = ProductUserModel
        fields = ['username','email','full_name','phone_number','password1','password2']

class productForms(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = '__all__'
        exclude = ['total_amount', 'created_by']
        widgets = {
            'production_date': forms.DateInput(attrs={
                'type':'date'
            })
        }