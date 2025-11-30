
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.contrib import messages
from .models import Booking
from .forms import BookingForm
from m_travel.destinations.models import Destination

# 1. CREATE: Захиалга өгөх (FBV)
@login_required
def create_booking(request, destination_id):
    destination = get_object_or_404(Destination, pk=destination_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user      # Нэвтэрсэн хэрэглэгчийг онооно
            booking.destination = destination # Аль аялал болохыг онооно
            
            # Нийт үнийг бодох (Model дээрээ save method бичсэн ч энд давхар байж болно)
            booking.total_price = destination.price * booking.number_of_people
            
            booking.save()
            messages.success(request, f"Your {destination.title} tour booking has been successfully created!")
            return redirect('user_bookings') # Миний захиалгууд руу шилжих
    else:
        form = BookingForm()

    return render(request, 'bookings/booking_form.html', {
        'form': form,
        'destination': destination
    })

# 2. READ: Миний захиалгууд (CBV)
class UserBookingsView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'bookings/user_bookings.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        # Зөвхөн тухайн нэвтэрсэн хэрэглэгчийн захиалгуудыг шүүж авна
        return Booking.objects.filter(user=self.request.user).order_by('-created_at')