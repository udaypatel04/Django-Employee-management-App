from django.db import models

# Create your models here.
class Emp(models.Model):
    name=models.CharField(max_length=150)
    department=models.CharField(max_length=10)
    email=models.EmailField(max_length=50)
    salary=models.DecimalField(max_digits=10,decimal_places=2,default=0)