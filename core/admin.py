from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Post

from core.models import CustomUser
# Register your models here.
@admin.register(CustomUser)
class CreateUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Qoshimcha malumot', {"fields":("bio",)}),
    )


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author']
