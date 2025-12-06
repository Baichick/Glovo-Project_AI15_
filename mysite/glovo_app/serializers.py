from rest_framework import serializers
from .models import (UserProfile, Category, Store, Contact_info, Address,
                     ProductCategory, Product, Review, Cart, CartItem, Order)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name',
                  'phone_number', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']


class StoreListSerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    avg_rating = serializers.SerializerMethodField()
    percent_rating = serializers.SerializerMethodField()
    total_people = serializers.SerializerMethodField()

    class Meta:
        model = Store
        fields = ['id', 'category', 'store_name', 'store_image', 'avg_rating', 'percent_rating', 'total_people']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_percent_rating(self, obj):
        return obj.get_percent_rating()

    def get_total_people(self, obj):
        return obj.get_total_people()


class StoreCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['id', 'category', 'store_name', 'store_image', 'description', 'owner']


class StoreDetailOwnerSerializers(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['id', 'category', 'store_name', 'store_image', 'description', 'owner']



class Contact_infoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Contact_info
        fields = ['id', 'name_contact', 'phone_number']


class AddressSerializers(serializers.ModelSerializer):
    class Meta:
        model =Address
        fields = ['id', 'address']


class ProductCategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = ['category_name']


class ProductListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'store', 'category', 'product_name', 'product_image', 'description', 'price']


class ProductCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'store', 'category', 'product_name', 'product_image', 'description', 'price']



class ProductForStoreSerializers(serializers.ModelSerializer):
    category = ProductCategorySerializers()

    class Meta:
        model = Product
        fields = ['id', 'category', 'product_name', 'product_image', 'description', 'price']



class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class CartSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['id', 'cart', 'store', 'product', 'quantity']


class OrderSerializers(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['cart', 'cart_item']


class StoreDetailSerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    store_products = ProductForStoreSerializers(read_only=True, many=True)
    contact_info = Contact_infoSerializers(read_only=True, many=True)
    address = AddressSerializers(read_only=True, many=True)
    percent_rating = serializers.SerializerMethodField()
    avg_rating = serializers.SerializerMethodField()
    total_people = serializers.SerializerMethodField()

    class Meta:
        model = Store
        fields = ['id', 'category', 'store_name', 'store_image', 'percent_rating', 'avg_rating', 'total_people',
                  'description', 'owner', 'store_products', 'contact_info', 'address',]

    def get_percent_rating(self, obj):
        return obj.get_percent_rating()

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_total_people(self, obj):
        return obj.get_total_people()