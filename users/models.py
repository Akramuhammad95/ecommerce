from django.db import models
from django.utils.timezone import now


from django.contrib.auth.models import AbstractUser 
# Create your models here.
class User(AbstractUser):

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    
#make a default adreess field
    address = models.TextField(blank=True, null=True)
   

    REQUIRED_FIELDS = ['email']
    def __str__(self):
        return self.username

