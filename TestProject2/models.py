from django.db import models
from django.core.validators import MinLengthValidator
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.
class UserModel(models.Model):
    Name = models.CharField(max_length=40)
    Email = models.EmailField(unique=True)
    Password = models.CharField(max_length=40,
                                validators=[MinLengthValidator(8)])
    is_active  = models.BooleanField(default=False)