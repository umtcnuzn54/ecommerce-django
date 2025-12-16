from rest_framework import serializers
from .models import Product, ProductVariant, ContactMessage, Address, Order, OrderItem
from django.contrib.auth.models import User
from .models import UserProfile
from .models import ProductImage 
class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']
class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ['id', 'size', 'stock']

class ProductSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True, read_only=True)
    images = ProductImageSerializer(many=True, read_only=True) 

    class Meta:
        model = Product
        fields = '__all__'  



class UserUpdateSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source='profile.phone', allow_blank=True, required=False)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone']

    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', {})
        phone = profile_data.get('phone')
        instance = super().update(instance, validated_data)

        if phone is not None:
            profile, _ = UserProfile.objects.get_or_create(user=instance)
            profile.phone = phone
            profile.save()

        return instance

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['id', 'label', 'full_address', 'is_default']


from rest_framework import serializers
from .models import Order, OrderItem
from datetime import timedelta

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product_name', 'quantity', 'price', 'image']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    estimated_delivery = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'order_id', 'address', 'total', 'installment', 'bank_name',
            'note', 'items', 'user', 'created_at', 'status',
            'tracking_number', 'estimated_delivery'  
        ]
        extra_kwargs = {
            'user': {'required': False, 'write_only': True}
        }
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        for item in items_data:
            OrderItem.objects.create(order=order, **item)
        return order
    
    def get_estimated_delivery(self, obj):
        
        return (obj.created_at + timedelta(days=7)).strftime('%d.%m.%Y')

from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'product', 'user', 'author', 'text', 'rating', 'created_at']
        extra_kwargs = {
            'user': {'required': False, 'write_only': True}
        }

    def get_author(self, obj):
        return obj.user.email


from .models import Favorite

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['id', 'product', 'added_at']
