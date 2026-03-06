from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    bio        = models.TextField(blank=True, null=True)
    avatar_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.username


class Review(models.Model):
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    movie_id    = models.IntegerField()
    movie_title = models.CharField(max_length=255, blank=True)
    poster_path = models.CharField(max_length=255, blank=True, null=True)
    rating      = models.IntegerField()
    text        = models.TextField()
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'movie_id')
        ordering        = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.movie_title} ({self.rating}★)"