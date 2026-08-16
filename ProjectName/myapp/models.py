from django.db import models
class Info(models.Model):
    Name = models.CharField(max_length=50)
    Age  = models.CharField(max_length=50)
    Contact = models.CharField(max_length=50)

class Product(models.Model):
    Product_Name = models.CharField(max_length=50)
    Product_Quantity = models.CharField(max_length=50)
    Product_Price = models.CharField(max_length=50)
    Product_Time = models.CharField(max_length=50)
    Product_Date = models.CharField(max_length=50)
    Product_Seller = models.CharField(max_length=50)
    Product_Category = models.CharField(max_length=50)