from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q
from bb_admin.models import Category,Product,Image
import os
from django.conf import settings
from django.core.files.storage import default_storage
from django.template.defaulttags import register
from .add_to_cart import Cart

import os.path
PROJECT_PATH = os.path.realpath(os.path.dirname(__file__))
TEMPLATE_DIRS = [
    os.path.join(PROJECT_PATH, 'templates/'),
]

# Create your views here.

def login(request):
    if request.method=="POST":
        a=request.POST["name"]
        b=request.POST["pass"]
        info=Users.objects.filter(Q(name=a) & Q(password=b))
        if info:
            request.session["uid"]=info[0].uid
            request.session["uname"]=info[0].name
            request.session.modified=True
            return redirect(index)
        else:
            messages.warning(request,"Invaild Login")
    return render(request,"user_login.html")
    
def user_register(request):
    #if not "uid" in request.session:
    #    return redirect(login)
    data={'result':''}
    if request.method=="POST":
        a=request.POST["name"]
        b=request.POST["mail"]
        c=request.POST["pass"]
        d=request.POST["phone"]
        e=request.POST["landmark"]
        f=request.POST["address"]
        g=request.POST["city"]
        h=request.POST["state"]
        i=request.POST["pin"]
        j=request.POST["country"]
        
        obj=Users(name=a,mail=b,password=c,phone_no=d,landmark=e,address=f,city=g,state=h,pincode=i,country=j)
        
        obj.save()
        messages.success(request,"Register successfully")
    data["result"]=Users.objects.all()
    return render(request,"user_register.html",data)

def index_s(request):
    data={}
    data["page"]='index'
    data["product"]=Product.objects.raw("select * from tbl_product p inner join tbl_cate cg on cg.cgid=p.cgid order by rand() limit 8 ")
    data["image"]={}
    for row in data["product"]:
        rw=Image.objects.filter(Q(pid=row.pid))
        if rw:
            data["image"][row.pid]=rw[0].image
        else:
            data["image"][row.pid]=''
    data["cate"]=Category.objects.all()
    return render(request,"index_s.html",data)
    
@register.filter
def getItem(a,k):
    if k in a :
        return os.path.join(settings.MEDIA_URL,'uploads',a[k])
    else:
        return ""
        
def shop_s(request):
    data={}
    data["page"]='shop'
    data["product"]=Product.objects.raw("select * from tbl_product p inner join tbl_cate cg on cg.cgid=p.cgid order by rand()")
    data["image"]={}
    for row in data["product"]:
        rw=Image.objects.filter(Q(pid=row.pid))
        if rw:
            data["image"][row.pid]=rw[0].image
        else:
            data["image"][row.pid]=''
    data["cate"]=Category.objects.all()
    return render(request,"shop_s.html",data)

def view_product_s(request,id):
    data={}
    data["page"]='view_product_s'
    data["product"]=Product.objects.get(pid=id)
    data["image"]=Image.objects.filter(Q(pid=id))
    for i,row in enumerate(data["image"]):
        row.image=os.path.join(settings.MEDIA_URL,'uploads',row.image)
        
    if request.method == "POST":
        obj = Cart(request.session)
        if obj.addItem(data["record"],data["images"][0],1):
            return redirect(add_to_cart) 
     
     #recommend product
    data["rimage"]={}
    data["rprod"]=Product.objects.raw("select * from tbl_product p inner join tbl_cate cg on cg.cgid=p.cgid where p.pid<>{} order by rand() limit 4".format(id))
    for row in data["rprod"]:
        data["rimage"][row.pid]=Image.objects.filter(Q(pid=row.pid))[0].image    
        
    data["pid"]=id
    data["first"]=os.path.join(settings.MEDIA_URL,'uploads',data["image"][0].image)
    data["cate"]=Category.objects.get(cgid=data["product"].cgid)
    return render(request,"view_product_s.html",data)
    

def myaccount(request):
    if not "uid" in request.session:
        return redirect(user_login)
    return render(request,"customer_home.html")

def add_to_cart(request):
	obj = Cart(request.session)
	data = {} 
	data["page"] = "add_to_cart"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"add_to_cart.html",data)

@register.filter
def getPname(e,f): 
	return e[f]["pname"]
	
@register.filter
def getImage(e,f): 
	return e[f]["image"]
	
@register.filter
def getPrice(e,f): 
	return e[f]["price"]
	
@register.filter
def getQty(e,f): 
	return e[f]["qty"]
	
def loginValidate(f):
	def wraps(*args,**kwargs):
		if "uid" in args[0].session:
			return f(*args,**kwargs)
		else:
			return redirect('customer_login')
	return wraps

@register.filter
def getTotal(e,f): 
	return e[f]["total"]

def cart_remove(request,id):
	obj = Cart(request.session)
	obj.removeItem(id)
	return redirect('add_to_cart')
    
	
def checkout(request):
	if 'uid' not in request.session:
		return redirect('customer_login')
	obj = Cart(request.session)
	data = {} 
	data={'result':''}
	
	data["info"] = Users.objects.get(uid=request.session["uid"])

	if request.method=='POST':
		a=request.POST["name"]
		b=request.POST["mail"]
		c=request.POST["password"]
		d=request.POST["phone_no"]
		e=request.POST["landmark"]
		f=request.POST["address"]
		g=request.POST["city"]
		h=request.POST["state"]
		i=request.POST["pincode"]
		j=request.POST["country"]
		user=Users.objects.get(uid=request.session["uid"])
		user.name=a
		user.mail=b
		user.password=c
		user.phone_no=d
		user.landmark=e
		user.address=f
		user.city=g
		user.state=h
		user.pincode=i
		user.country=j
		user.save()
		
		a = str(datetime.now().strftime("%Y%m%d%H%M%S"))
		b = datetime.now().strftime("%Y-%m-%d")
		c = user.uid
		d = obj.getTotal()
		e = request.POST["pay_mode"]
		f = "Order Placed"
		order=Orders(ono=a,odate=b,uid=c,total_amt=d,pay_mode=e,dstatus=f)
		order.save()
		
		rows = obj.getItems()
		
		for i in rows:
			pid = i
			pname = rows[i]["pname"]
			price = rows[i]["price"]
			qty = rows[i]["qty"]
			total = rows[i]["total"]
			image = rows[i]["image"]
			
			order=Order_items(ono=a,pid=pid,pname=pname,price=price,qty=qty,total=total,image=image)
			order.save()
		
		obj.clearCart()
		return redirect('index')
	
	data["result"] = Users.objects.all()
	data["page"] = "checkout"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"checkout.html",data)

def my_profile(request):
	obj = Cart(request.session)
	data = {} 
	data["page"] = "my_profile"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"my_profile.html",data)

@loginValidate	
def customer_home(request):
	obj = Cart(request.session)
	data = {} 
	data["result"] = Users.objects.all()
	data["info"] = Users.objects.get(uid=request.session["uid"])
	data["page"] = "customer_home"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"customer_home.html",data)

@loginValidate		
def customer_order(request):
	obj = Cart(request.session)
	data = {} 
	data["result"] = Orders.objects.filter(Q(uid=request.session["uid"]))
	data["page"] = "customer_order"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"customer_order.html",data)

@loginValidate		
def customer_order_details(request,ono):
	obj = Cart(request.session)
	data = {} 
	data["info"] = Orders.objects.filter(Q(ono=ono))[0]
	data["user"]  =Users.objects.filter(Q(uid=data["info"].uid))[0]
	data["result"]=Order_items.objects.filter(Q(ono=ono))
	data["details"] = Users.objects.get(uid=request.session["uid"])
	data["results"] = Orders.objects.filter(Q(uid=request.session["uid"]))
	data["page"] = "shop"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"customer_order_details.html",data)

@loginValidate		
def change_password(request):
	obj = Cart(request.session)
	data = {} 
	if request.method=='POST':
		a=request.POST["password"]
		b=request.POST["rpassword"]
		user=Users.objects.get(uid=request.session["uid"])
		user.password=a
		user.rpassword=b
		user.save()
		messages.success(request,"Password Changed Successfully.")
	data["record"]=Users.objects.get(uid=request.session["uid"])
	data["uid"] = request.session["uid"]
	data["page"] = "change_password"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"change_password.html",data)

@loginValidate		
def change_address(request):
	obj = Cart(request.session)
	data = {} 
	if request.method=='POST':
		a=request.POST["address"]
		user=Users.objects.get(uid=request.session["uid"])
		user.address=a
		user.save()
		messages.success(request,"Address Changed Successfully.")
	data["record"]=Users.objects.get(uid=request.session["uid"])
	data["uid"] = request.session["uid"]
	data["result"] = Users.objects.all()
	data["page"] = "change_address"
	data["items"] = obj.getItems()
	data["total"] = obj.getTotal()
	data["categoty"] = Category.objects.all()
	return render(request,"change_address.html",data)    
 