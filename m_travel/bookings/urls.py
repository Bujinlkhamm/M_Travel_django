from django.urls import path
from .views import create_booking, UserBookingsView

urlpatterns = [
    # Захиалга үүсгэх зам (destination_id шаардлагатай)
    path('create/<int:destination_id>/', create_booking, name='create_booking'),
    
    # Миний захиалгууд
    path('my-bookings/', UserBookingsView.as_view(), name='user_bookings'),
]