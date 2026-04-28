from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('edit-profile/', edit_profile, name='edit_profile'),
    path('change-password/', change_password_view, name='change_password_view'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/update/<int:id>/', views.category_update, name='category_update'),
    path('categories/delete/<int:id>/', views.category_delete, name='category_delete'),

    # Book
    path('books/', views.book_list, name='book_list'),
    path('home/', views.home, name='home'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/update/<int:id>/', views.book_update, name='book_update'),
    path('books/delete/<int:id>/', views.book_delete, name='book_delete'),

    # Extra
    path('category/<int:category_id>/books/', views.books_by_category, name='books_by_category'),
]
