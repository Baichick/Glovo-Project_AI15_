from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG')
    ROLE_CHOICES = (
    ('client', 'client'),
    ('courier', 'courier'),
    ('owner', 'owner')
    )
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='client')
    user_image = models.ImageField(upload_to='user_images')

    def __str__(self):
        return self.username


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name


class Store(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    store_name = models.CharField(max_length=32, unique=True)
    store_image = models.ImageField(upload_to='store_images')
    description = models.TextField(null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.category} - {self.store_name}'

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum((review.rating for review in reviews)) / reviews.count(), 1)
        return 0

    def get_percent_rating(self):
        reviews = self.reviews.all()
        number = 0
        if reviews:
            for i in reviews:
                if i.rating > 3:
                    number += 1
            return f'{round((number * 100) / reviews.count())}%'
        return '0%'


    def get_total_people(self):
        review = self.reviews.all()
        num = 0
        if review:
            for i in review:
                if i.rating > 3:
                    num += 1
            if num > 500:
                return '500+'
            return num
        return 0




class Contact_info(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='contact_info')
    name_contact = models.CharField(max_length=32)
    phone_number = PhoneNumberField(region='KG')


class Address(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='address')
    address = models.CharField(max_length=60)


class ProductCategory(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name


class Product(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='store_products')
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    description = models.TextField(null=True, blank=True)
    product_image = models.ImageField(upload_to='product_images')
    price = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return f'{self.store} - {self.product_name}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    def __str__(self):
        return f'{self.user} - {self.comment} - {self.rating}'


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f'{self.cart} - {self.product}'


class Order(models.Model):
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    STATUS_CHOICES = (
    ('Ожидает обработки', 'Ожидает обработки'),
    ('В процессе доставки', 'В процессе доставки'),
    ('Доставлен', 'Доставлен'),
    ('Отменен', 'Отменен')
    )
    status_order = models.CharField(max_length=25, choices=STATUS_CHOICES, default='Ожидает обработки')
    address = models.TextField()


class Courier(models.Model):
    courier = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    COURIER_STATUS = (
    ('В процессе доставки', 'В процессе доставки'),
    ('Доставлен', 'Доставлен')
    )
    status_courier = models.CharField(max_length=20, choices=COURIER_STATUS, default='В процессе доставки')














