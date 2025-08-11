from django.db import models
from posts.models import Cafe
from accounts.models import CustomUser

# Create your models here.


class CreateCustomer(models.Model):
    cafe = models.ForeignKey(Cafe, on_delete=models.CASCADE)
    phone_number = models.IntegerField(unique=True, max_length=11, min_length=11)
    
    
