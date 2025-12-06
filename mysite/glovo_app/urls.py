from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (UserProfileViewSet, CategoryViewSet, StoreListView, Contact_infoViewSet,
                    AddressViewSet, ProductCategoryViewSet, ProductListViewSet, ProductCreateView, ProductUpdateDeleteView,
                    ReviewViewSet,
                    CartViewSet, CartItemViewSet, StoreCreateView, StoreDetailView, StoreDetailOwnerView, ProductDetailViewSet,
                    RegisterView, CustomLoginView, LogoutView, OrderCreateView)


router = DefaultRouter()
router.register(r'user', UserProfileViewSet, basename='user')
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'contact', Contact_infoViewSet, basename='contact')
router.register(r'address', AddressViewSet, basename='address')
router.register(r'product_category', ProductCategoryViewSet, basename='product_category')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart_item', CartItemViewSet, basename='cart_item')



urlpatterns = [
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),

    path('', include(router.urls)),
    path('store/', StoreListView.as_view(), name='store-list'),
    path('store/<int:pk>/', StoreDetailView.as_view(), name='store-detail'),
    path('store_create/', StoreCreateView.as_view(), name='store-create'),
    path('store_create/<int:pk>/', StoreDetailOwnerView.as_view(), name='store-owner-detail'),

    path('product/', ProductListViewSet.as_view(), name='product-list'),
    path('product/<int:pk>', ProductDetailViewSet.as_view(), name='product-detail'),
    path('product_create/', ProductCreateView.as_view(), name='product-create'),
    path('product_create/<int:pk>/', ProductUpdateDeleteView.as_view(), name='product-detail-owner'),

    path('order/', OrderCreateView.as_view(), name='order-list-create')
]