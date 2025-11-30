from django import forms
from .models import Destination, Category, Review 


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['title', 'category', 'description', 'image', 'price', 'duration_days', 'location']
        
        # Bootstrap class-уудыг талбар бүрт оноох
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Destination Title'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Detailed Information'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price (₮)'}),
            'duration_days': forms.NumberInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location'}),
        }
        
        


# Review-д зориулсан Choices (1-5 од)
RATING_CHOICES = [
    (1, '⭐ Poor'),
    (2, '⭐⭐ Bad'),
    (3, '⭐⭐⭐ Average'),
    (4, '⭐⭐⭐⭐ Good'),
    (5, '⭐⭐⭐⭐⭐ Excellent'),
]

# Шинэ ReviewForm
class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Write your review here...'}),
        }
        labels = {
            'comment': 'Comment',
            'rating': 'Rating'
        }