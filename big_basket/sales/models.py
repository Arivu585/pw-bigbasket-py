from django.db import models
from datetime import date

class Users(models.Model):
	uid=models.AutoField(primary_key=True)
	name=models.CharField(max_length=150)
	mail=models.CharField(max_length=150)
	password=models.CharField(max_length=150)
	phone_no=models.IntegerField()
	landmark=models.CharField(max_length=150)
	address=models.CharField(max_length=300)
	city=models.CharField(max_length=150)
	state=models.CharField(max_length=150)
	pincode=models.IntegerField()
	country=models.CharField(max_length=150)
	
	class Meta:
		db_table="tbl_users"
		
class Orders(models.Model):
	oid=models.AutoField(primary_key=True)
	ono=models.CharField(max_length=150)
	odate=models.CharField(max_length=150)
	uid=models.IntegerField()
	total_amt=models.IntegerField()
	pay_mode=models.CharField(max_length=150)
	dstatus=models.CharField(max_length=150)
	
	class Meta:
		db_table="tbl_orders"
		
class Order_items(models.Model):
	id=models.AutoField(primary_key=True)
	ono=models.CharField(max_length=150)
	pid=models.IntegerField()
	pname=models.CharField(max_length=150)
	price=models.IntegerField()
	qty=models.CharField(max_length=150)
	total=models.IntegerField()
	image=models.CharField(max_length=150)
	
	class Meta:
		db_table="tbl_order_items"
