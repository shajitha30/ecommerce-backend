from django.urls import path
from .views import LandingPageView, ProductListView, ProductDetailView, CategoryListView

urlpatterns = [
    path('', ProductListView.as_view(), name='product-list'),
    path('landing/', LandingPageView.as_view(), name='landing-page'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]
