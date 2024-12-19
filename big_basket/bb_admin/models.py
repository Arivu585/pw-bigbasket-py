from django.db import models

# Create your models here.

class Category(models.Model):
    cgid=models.AutoField(primary_key=True)
    cgname=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_cate"
        
class Product(models.Model):
    pid=models.AutoField(primary_key=True)
    cgid=models.IntegerField()
    pname=models.CharField(max_length=100)
    price=models.CharField(max_length=100)
    descp=models.CharField(max_length=500)
    
    class Meta:
        db_table="tbl_product"
        
class User(models.Model):
    uid=models.AutoField(primary_key=True)
    uname=models.CharField(max_length=100)
    upass=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_user"
    
class Image(models.Model):
    id=models.AutoField(primary_key=True)
    pid=models.IntegerField()
    image=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_image"