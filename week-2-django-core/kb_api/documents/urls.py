from django.urls import path
from . import views

urlpatterns = [
    path('documents/', views.document_list_unoptimized, name='document_list_unoptimized'),
    path('optimized-documents/', views.document_list_optimized, name='document_list_optimized'),
]