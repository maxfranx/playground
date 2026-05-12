
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.home, name='about'),
    path('pages/', views.page_list, name='pages'),
    path('pages/<int:pk>/', views.page_detail, name='page_detail'),
    path('create/', views.page_create, name='create'),
    path('edit/<int:pk>/', views.page_edit, name='edit'),
    path('delete/<int:pk>/', views.page_delete, name='delete'),
]
