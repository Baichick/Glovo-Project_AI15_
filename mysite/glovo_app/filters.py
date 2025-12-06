from django_filters.rest_framework import FilterSet
from .models import Store, Product


class StoreFilter(FilterSet):
    class Meta:
        model = Store
        fields = {
            'category':['exact']
        }


class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'category': ['exact']
        }