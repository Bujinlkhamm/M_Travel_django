
from django.contrib import admin
from .models import Destination, Category, Review

# 1. Destination Model-ийн админ тохиргоо
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    # 1. list_display: Жагсаалтад харагдах талбарууд
    list_display = ('title', 'category', 'price', 'duration_days', 'created_at')
    
    # 2. list_filter: Категори болон огноогоор шүүх
    list_filter = ('category', 'created_at', 'duration_days')
    
    # 3. search_fields: Гарчиг болон тайлбараар хайх
    search_fields = ('title__icontains', 'description__icontains')
    
    # 4. ordering: Үүсгэсэн огноогоор буурах эрэмбээр эрэмбэлэх
    ordering = ('-created_at',)
    
    # 5. prepopulated_fields: Title-ийг бичихэд Slug автоматаар үүсгэх
    prepopulated_fields = {'slug': ('title',)} 


# 2. Review Model-ийн админ тохиргоо
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('destination', 'user', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('comment',)

# 3. Category Model-ийг энгийнээр бүртгэх
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)