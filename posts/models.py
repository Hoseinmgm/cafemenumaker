from django.db import models
from accounts.models import *
# Create your models here.


class Cafe(models.Model):
    title = models.CharField(unique=True, max_length=56)
    address = models.CharField(max_length=128,unique=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title


# class MenuCategory(models.Model):
#     title = models.CharField(unique=True, max_length=56, choices=())
#     menu = models.ForeignKey(Cafe, on_delete=models.CASCADE)

#     # categories= ["burgers", "pizza","salads", "drinks"]
#     # cat_choices= [(i , index) for i in categories ]

#     def __str__(self):
#         return self.title

class MenuItem(models.Model):
    title = models.CharField(max_length=128)
    price = models.IntegerField()
    discount = models.IntegerField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    description = models.TextField()
    image = models.ImageField(upload_to='media/images/')
    cafe = models.ForeignKey(Cafe, on_delete=models.CASCADE)
    category = models.CharField(choices=([("burgers", "burgers"), ("pizza", "pizza"), (
        "salads", "salads"), ("drinks", "drinks"), ("coffee", "coffee"), ("دسته بندی نشده", "دسته بندی نشده")]), max_length=56, blank=True, default="دسته بندی نشده")

    def __str__(self):
        return self.title
