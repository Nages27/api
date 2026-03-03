from django.db import models

class product(models.Model):
    prod_name=models.CharField(max_length=40)
    description=models.CharField(max_length=200)
    price=models.IntegerField()