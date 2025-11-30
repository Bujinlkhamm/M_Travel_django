from django.contrib.auth import forms as auth_forms
from django import forms
from .models import CustomUser, Profile

# 1. CustomUser Бүртгэлийн Форм (Registration Form)
class CustomUserCreationForm(auth_forms.UserCreationForm):
    # AbstractUser-ийн үндсэн талбаруудыг авах
    class Meta(auth_forms.UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email') # Зөвхөн username, email-ийг авна

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Bootstrap style нэмэх
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        
        # Email-ийг заавал бөглүүлэх
        self.fields['email'].required = True

# 2. Профайл болон CustomUser-ийг хамтад нь засах форм
class UserEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('email',)
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('avatar', 'phone_number', 'bio')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})