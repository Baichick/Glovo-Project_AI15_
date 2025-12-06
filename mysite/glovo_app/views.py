from rest_framework import viewsets
from rest_framework import generics, status, permissions
from .serializers import (UserProfileSerializers, CategorySerializers, StoreListSerializers, Contact_infoSerializers,
                          AddressSerializers, ProductCategorySerializers, ProductListSerializers, ReviewSerializers,
                          CartSerializers, CartItemSerializers, StoreCreateSerializers, StoreDetailSerializers,
                          ProductCreateSerializers, StoreDetailOwnerSerializers, UserSerializer, LoginSerializer, OrderSerializers)

from .models import (UserProfile, Category, Store, Contact_info, Address,
                     ProductCategory, Product, Review, Cart, CartItem, Order)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import StoreFilter, ProductFilter
from .pagination import StorePagination, ProductPagination


from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import ReviewOwner, StoreOwner, ProductOwner, ReviewClient


class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers


class StoreListView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = StoreFilter
    search_fields = ['store_name']
    pagination_class = StorePagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class StoreDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreDetailSerializers


class StoreDetailOwnerView(generics.RetrieveAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreDetailOwnerSerializers
    permission_classes = [StoreOwner]


class StoreCreateView(generics.ListCreateAPIView):
    serializer_class = StoreCreateSerializers
    permission_classes = [StoreOwner]

    def get_queryset(self):
        return Store.objects.filter(owner__id=self.request.user.id  )


class Contact_infoViewSet(viewsets.ModelViewSet):
    queryset = Contact_info.objects.all()
    serializer_class = Contact_infoSerializers


class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializers


class ProductCategoryViewSet(viewsets.ModelViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializers


class ProductListViewSet(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    ordering_fields = ['price']
    search_fields = ['product_name']
    pagination_class = ProductPagination


class ProductDetailViewSet(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializers


class ProductCreateView(generics.ListCreateAPIView):
    serializer_class = ProductCreateSerializers
    permission_classes = [ProductOwner]

    def get_queryset(self):
        return Product.objects.filter(store__owner__id=self.request.user.id)


class ProductUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers
    permission_classes = [ProductOwner]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [ReviewOwner, ReviewClient]


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializers


class CartItemViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializers


    def get_queryset(self):
       return CartItem.objects.filter(cart__user=self.request.user)


class OrderCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializers