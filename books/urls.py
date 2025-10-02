from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('categories/', views.category_list, name='category_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('books/list/', views.book_list, name='books_list'),          # List of books
    path('books/<int:pk>/', views.book_detail, name='book_detail'),   # Book detail page
]


