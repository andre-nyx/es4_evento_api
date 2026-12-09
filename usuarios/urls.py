from django.urls import path
from .views import CategoriaDetailView, CategoriaListView, EtiquetaDetailView,  EtiquetaListView, ProfileView, RegisterView

urlpatterns = [
    path('auth/profile/', ProfileView.as_view(), name='profile'),
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('categorias/<int:pk>/', CategoriaDetailView.as_view(), name='categoria-detail'),
    path('etiquetas/<int:pk>/', EtiquetaDetailView.as_view(), name='etiqueta-detail'),
]