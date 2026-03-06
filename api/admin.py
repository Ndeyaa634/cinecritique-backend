from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Review

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display  = ['username', 'email', 'date_joined']
    fieldsets     = UserAdmin.fieldsets + (
        ('Profil', {'fields': ('bio', 'avatar_url')}),
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display  = ['user', 'movie_title', 'rating', 'created_at']
    list_filter   = ['rating']
    search_fields = ['user__username', 'movie_title']