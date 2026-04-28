from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import UserModel, ProfileModel
from .models import Category, Book

class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    pass

class ProfileForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = ['full_name', 'phone', 'address', 'profile_pic']

class CustomPasswordChangeForm(PasswordChangeForm):
    pass



class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'publish_date', 'cover', 'category']
        
        widgets = {
            'publish_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            })
        }
        
        
        
