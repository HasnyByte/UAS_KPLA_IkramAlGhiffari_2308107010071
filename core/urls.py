from django.urls import path
from books import views

urlpatterns = [
    path('api/books/', views.book_list),
    path('api/books/<int:book_id>/', views.book_detail),
]
