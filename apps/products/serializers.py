from rest_framework import serializers
from .models import Product, Category, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        Fields = ['id', 'name', 'slug']
  
class ProductImageSerializer(serializers.ModelSerializer):  # ✅ missing class add ki
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_primary']  


class ProductSerializer(serializers.ModelSerializer):
      images = ProductImageSerializer(many=True, read_only=True)
      category_name = serializers.CharField(source='category_name', read_only=True)
      seller_name = serializers.CharField(source='seller.username', read_only=True)
      average_rating = serializers.FloatField(read_only=True)
      uploaded_images = serializers.ListField(
          child=serializers.ImageField(), write_only=True, required=False
      )
      
      class Meta:
          model = Product
          fields = [
              'id', 'title', 'description', 'price', 'stock', 'is_avaliable',
              'category', 'category_name', 'seller', 'seller_name',
              'images', 'uploaded_images', 'average_rating', 'created_at', 'updated_at'
          ]
          read_only_fields = ['id', 'seller', 'created_at', 'updated_at']
          
      def create(self, validated_data):
              images = validated_data.pop('uploaded_images',[])
              product = Product.objects.create(**validated_data)
              for i, image in enumerate(images):
                  ProductImage.objects.create(product=product, image=image, is_primary=(i == 0))
              return Product
              
               
