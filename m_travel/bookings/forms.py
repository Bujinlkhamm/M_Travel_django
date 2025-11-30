from django import forms
from django.utils import timezone
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['start_date', 'number_of_people']
        widgets = {
            'start_date': forms.DateInput(attrs={
                'type': 'date', # HTML5 Datepicker гаргана
                'class': 'form-control',
                'min': timezone.now().date() # Өнөөдрөөс өмнөх өдрийг сонгохгүй байх (HTML талд)
            }),
            'number_of_people': forms.NumberInput(attrs={
                'class': 'form-control', 
                'min': 1,
                'placeholder': 'Хүний тоо'
            }),
        }
        labels = {
            'start_date': 'Эхлэх огноо',
            'number_of_people': 'Аялагчдын тоо'
        }

    # Сервер талын баталгаажуулалт (Validation)
    def clean_start_date(self):
        start_date = self.cleaned_data['start_date']
        if start_date < timezone.now().date():
            raise forms.ValidationError("Өнгөрсөн огноо сонгох боломжгүй!")
        return start_date