
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db.models import Avg # Дундаж тооцоход хэрэгтэй
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Destination, Category, Review
from .forms import DestinationForm, ReviewForm # ReviewForm-ийг импортлов
from django.db.models import Q


# READ: Жагсаалт харах (Бүх хүнд нээлттэй)
class DestinationListView(ListView):
    model = Destination
    template_name = 'destinations/destination_list.html'
    context_object_name = 'destinations'
    paginate_by = 6  # Нэг хуудсанд 6 аялал харагдана

    def get_queryset(self):
        queryset = super().get_queryset()
        # Хайлт (Search) болон Категори шүүлтүүр
        q = self.request.GET.get('q')
        cat_id = self.request.GET.get('category')

        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) | Q(description__icontains=q)
            )
        if cat_id:
            queryset = queryset.filter(category_id=cat_id)
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all() # Шүүлтүүрт ашиглана
        return context

# READ: Дэлгэрэнгүй харах (Бүх хүнд нээлттэй)
class DestinationDetailView(DetailView):
    model = Destination
    template_name = 'destinations/destination_detail.html'
    context_object_name = 'destination'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        destination = self.get_object()
        
        # Сэтгэгдлийн дундаж үнэлгээг тооцох
        avg_rating = destination.reviews.aggregate(Avg('rating'))['rating__avg']
        context['average_rating'] = round(avg_rating, 1) if avg_rating else 0
        
        # Сэтгэгдлийн формыг бэлдэх
        context['review_form'] = ReviewForm()
        
        # Тухайн аялал дээрх бүх сэтгэгдлийг авах
        context['reviews'] = destination.reviews.order_by('-created_at')
        
        return context

# CREATE: Аялал нэмэх (Зөвхөн нэвтэрсэн хүн)
class DestinationCreateView(LoginRequiredMixin, CreateView):
    model = Destination
    form_class = DestinationForm
    template_name = 'destinations/destination_form.html'
    success_url = reverse_lazy('destination_list') # Амжилттай бол жагсаалт руу үсрэнэ
    
    def form_valid(self, form):
        # Хэрэв та Model дээрээ 'author' гэсэн талбар нэмсэн бол энд user-ийг онооно
        # form.instance.author = self.request.user 
        return super().form_valid(form)

# UPDATE: Аялал засах (Зөвхөн нэвтэрсэн хүн)
class DestinationUpdateView(LoginRequiredMixin, UpdateView):
    model = Destination
    form_class = DestinationForm
    template_name = 'destinations/destination_form.html'
    
    def get_success_url(self):
        return reverse_lazy('destination_detail', kwargs={'pk': self.object.pk})

#    DELETE: Аялал устгах (Зөвхөн нэвтэрсэн хүн)
class DestinationDeleteView(LoginRequiredMixin, DeleteView):
    model = Destination
    template_name = 'destinations/destination_confirm_delete.html'
    success_url = reverse_lazy('destination_list')
    



# CREATE: Сэтгэгдэл нэмэх (Function Based View)
@login_required
def post_review(request, destination_id):
    destination = get_object_or_404(Destination, pk=destination_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        
        # Хэрэглэгч өмнө нь сэтгэгдэл үлдээсэн эсэхийг шалгах (Нэг хэрэглэгч нэг л удаа)
        if Review.objects.filter(user=request.user, destination=destination).exists():
             messages.error(request, "You have already reviewed this destination.")
             return redirect('destination_detail', pk=destination_id)

        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.destination = destination
            review.save()
            messages.success(request, "Review added successfully!")
        else:
            messages.error(request, "Error adding review. Please check your rating.")

    # Redirect back to the detail page on success or error
    return redirect('destination_detail', pk=destination_id)