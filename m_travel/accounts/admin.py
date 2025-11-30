
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Profile

# Profile-ийг CustomUser-ийн админ хуудас дотор Inline хэлбэрээр харуулах
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Management Profile'
    
# CustomUser-ийг өргөтгөх
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # 1. inlines: Profile-ийг үндсэн User-ийн доор харуулах
    inlines = (ProfileInline, )
    
    # 2. list_display: Жагсаалтад нэмэлт Email талбарыг оруулах
    list_display = ('username', 'email', 'first_name', 'is_staff')
    
    # 3. fieldsets: Үндсэн талбаруудыг бүлэглэн зохион байгуулах (UserAdmin-ийг өргөтгөв)
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Information', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser','groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # 4. search_fields: И-мэйл болон Username-ээр хайх
    search_fields = ('username', 'email')
    
    # 5. ordering: Username-ээр эрэмбэлэх
    ordering = ('username',)