from django import forms 
from .models import UserModel

class UserSignUpform(forms.ModelForm):
    class Meta :
        model  = UserModel
        fields = ['Name','Email','Password']
        labels = {'Name':'User Name',
                  'Email': 'User Email',
                  'Password':'User Password'}
        widgets = {'Name':forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter your Name'}),
                   'Email':forms.EmailInput(attrs={'class':'form-control','placeholder':'Enter your Email'}),
                   'Password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter your Password'})}
        error_messages={
            'Name':{
                'required':'Please Enter Your Name',
                'max_length':'Name Cannot Exceeds 30 Characters',
            },
            'Email':{
                'required':'Please Enter your Email address',
                'invalid':'Please Enter a valid Email',
            },
            'Password':{
                'required':'Please Enter your Password',
                'min_length':'Password must be atleast 8 characters long',
            },
        }

# We are Not Using The ModelForm Form because it Validates according there condition like 
# 1) Email should be Unique, but in Login Form we do not want this because we are fetching the email from database and 
# checking the our email with saved email in database

# class UserLoginForm(forms.ModelForm):
#     class Meta:
#         model = UserModel
#         fields = ['Email','Password']
        # widgets = {
        #     'Email':forms.EmailInput(attrs={'class':'form-control'}),
        #     'Password':forms.PasswordInput(attrs={'class':'form-control'})
        # }
        # error_messages= {'Email':{'required':'Enter Valid Email'},
        #                  'Password':{
        #                      'required':'Please Enter Your Password',
        #                      'min_length':'Password must be atleast 8 characters long',
        #                  },}

class UserLoginForm(forms.Form):
        Email = forms.EmailField(
             widget=forms.EmailInput(attrs={'class':'form-control'}),
             error_messages={'required':'Enter a valid Email',
                             'invalid':'Enter a valid Email Address',}
        )
        Password = forms.CharField(
             widget=forms.PasswordInput(attrs={'class':'form-control'}),
             min_length=8,
             error_messages={'required':'Please Enter Valid Password',
                             'min_length':'Password must be atleast 8 Characters long',}
        )