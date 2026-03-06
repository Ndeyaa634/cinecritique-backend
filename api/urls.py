from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView,
    ProfileView, UserDetailView,
    ReviewListCreateView, ReviewDetailView,
    MyReviewsView, TopRatedView,
)

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(),  name='register'),
    path('auth/login/',    LoginView.as_view(),     name='login'),
    path('auth/logout/',   LogoutView.as_view(),    name='logout'),
    path('auth/profile/',  ProfileView.as_view(),   name='profile'),

    # Users
    path('users/<str:username>/', UserDetailView.as_view(), name='user-detail'),

    # Reviews
    path('reviews/',          ReviewListCreateView.as_view(), name='reviews'),
    path('reviews/mine/',     MyReviewsView.as_view(),        name='my-reviews'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(),     name='review-detail'),

    # Top rated
    path('movies/top-rated/', TopRatedView.as_view(), name='top-rated'),
]