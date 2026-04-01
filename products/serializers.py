from rest_framework import serializers
from .models import Product, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Product
        fields = (
            'id', 'name', 'description', 'price', 'category', 'category_id',
            'image_url', 'stock', 'is_active', 'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at')


class LandingPageSerializer(serializers.Serializer):
    """Composite response for the landing page."""
    welcome_message = serializers.CharField()
    featured_products = ProductSerializer(many=True)
    total_products = serializers.IntegerField()
