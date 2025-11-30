
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator

# 1. Custom User Model
class CustomUser(AbstractUser):
    username = models.CharField(
        max_length=150, 
        unique=True, 
        validators=[MinLengthValidator(3)],
        help_text="The username must be at least 3 characters long"
    )
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    password = models.CharField(max_length=128)
    # Additional fields can be added here
    is_tour_guide = models.BooleanField(default=False)

    def __str__(self):
        return self.username

# 2. Profile Model (User-тэй OneToOne харилцаатай)
class Profile(models.Model):
    user = models.OneToOneField(
        CustomUser, 
        on_delete=models.CASCADE, 
        related_name='profile'
    )
    avatar = models.ImageField(
        upload_to='avatars/', 
        default='avatars/default.png', 
        blank=True
    )
    phone_number = models.CharField(
        max_length=15, 
        blank=True, 
        null=True
    )
    bio = models.TextField(
        blank=True, 
        null=True, 
        help_text="A short biography of the user"
    )

    def __str__(self):
        return f"{self.user.username}'s Profile"