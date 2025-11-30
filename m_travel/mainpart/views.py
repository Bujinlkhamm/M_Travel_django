from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView
from m_travel.destinations.models import Destination  # Destination моделийг дуудна

class HomeView(TemplateView):
    template_name = 'mainpart/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Хамгийн сүүлд нэмэгдсэн 3 аялалыг нүүр хуудсанд харуулах
        # .order_by('-created_at')[:3] нь сүүлийн 3-ыг авна гэсэн үг
        context['recent_destinations'] = Destination.objects.order_by('-created_at')[:3]
        return context

class AboutView(TemplateView):
    template_name = 'mainpart/about.html'