from modeltranslation.admin import TranslationAdmin
from django.contrib import admin
from .models import (UserProfile, Category, Store, ProductCategory, Product, Contact_info,
                     Address, Review, Cart, CartItem)


class ContactInfoInline(admin.TabularInline):
    model = Contact_info
    extra = 1


class AddressInline(admin.TabularInline):
    model = Address
    extra = 1


admin.site.register(UserProfile)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Product)
admin.site.register(Review)

@admin.register(Store)
class StoreAdmin(TranslationAdmin):
    inlines = [ContactInfoInline, AddressInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Category, ProductCategory)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
