from rest_framework import generics, filters, status
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer, LandingPageSerializer


class LandingPageView(APIView):
    """
    GET /api/products/landing/
    Returns a welcome message + featured products (no auth required).
    """
    permission_classes = [AllowAny]

    def get(self, request):
        featured = Product.objects.filter(is_active=True).order_by('-created_at')[:6]
        data = {
            "welcome_message": "Welcome to our store! Discover our latest products.",
            "featured_products": featured,
            "total_products": Product.objects.filter(is_active=True).count(),
        }
        serializer = LandingPageSerializer(data)
        return Response(serializer.data)


class ProductListView(generics.ListAPIView):
    """
    GET /api/products/
    Lists all active products. Supports search and ordering.
    Query params:
        ?search=<term>   – search name & description
        ?ordering=price  – sort by field (prefix with '-' to reverse)
        ?category=<id>   – filter by category id
    """
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'name', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True)
        category_id = self.request.query_params.get('category')
        if category_id:
            qs = qs.filter(category_id=category_id)
        return qs


class ProductDetailView(generics.RetrieveAPIView):
    """
    GET /api/products/<pk>/
    Returns a single product.
    """
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]


class CategoryListView(generics.ListAPIView):
    """
    GET /api/products/categories/
    Lists all categories.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
