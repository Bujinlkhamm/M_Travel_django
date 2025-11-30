from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DetailView, UpdateView
from django.contrib import messages
from django.db import transaction # Хоёр моделийг нэг дор хадгалахын тулд

from .forms import CustomUserCreationForm, UserEditForm, ProfileEditForm
from .models import CustomUser, Profile

# 1. Бүртгүүлэх (Register) - CBV
class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login') # Бүртгүүлсний дараа нэвтрэх хуудас руу

    def form_valid(self, form):
        response = super().form_valid(form)
        # Хэрэглэгч үүсгэгдсэний дараа Profile моделийг автоматаар үүсгэх
        Profile.objects.create(user=self.object)
        messages.success(self.request, "Welcome! Your account has been created successfully. Please log in.")
        return response

# 2. Профайл харах (Profile Detail) - CBV
class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = CustomUser
    template_name = 'accounts/profile_detail.html'
    context_object_name = 'user_obj'
    
    # Зөвхөн өөрийн профайлыг харахын тулд get_object-ийг өөрчилнө
    def get_object(self, queryset=None):
        return self.request.user

# 3. Профайл засах (Profile Edit) - FBV (Хоёр форм зэрэг ажиллах тул)
@login_required
@transaction.atomic # Аль нэг нь алдаа гарвал бүгдийг нь буцаах
def profile_edit(request):
    user_form = UserEditForm(instance=request.user)
    profile_form = ProfileEditForm(instance=request.user.profile)
    
    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        # Зургийг заавал request.FILES-аас авах ёстой!
        profile_form = ProfileEditForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('profile_detail', pk=request.user.pk)
        else:
            messages.error(request, 'Error occurred. Please check the fields.')

    return render(request, 'accounts/profile_edit.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })