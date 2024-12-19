from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Category
from .models import Product
from .models import User
from .models import Image
from django.contrib import messages
from django.db.models import Q

import os
from django.conf import settings
from django.core.files.storage import default_storage
from .help import allowed_extensions,get_extensions

# Create your views here.

def login(request):
    if request.method=="POST":
        a=request.POST["name"]
        b=request.POST["pass"]
        info=User.objects.filter(Q(uname=a) & Q(upass=b))
        if info:
            request.session["uid"]=info[0].uid
            request.session["uname"]=info[0].uname
            request.session.modified=True
            return redirect(index)
        else:
            messages.warning(request,"Invaild Login")
    return render(request,"login.html")
    
def logout(request):
    del request.session["uid"]
    del request.session["uname"]
    request.session.modified=True
    return redirect(login) 
    
def index(request):
    if not "uid" in request.session:
        return redirect(login)
    return render(request,"index.html")
    
def add_category(request):
    if not "uid" in request.session:
        return redirect(login)
    data={'result':''}
    if request.method=="POST":
        a=request.POST["cgname"]
        obj=Category(cgname=a)
        obj.save()
        messages.success(request,"Category Added successfully")
    data["result"]=Category.objects.all()
    return render(request,"add_category.html",data)

def add_product(request):
    if not "uid" in request.session:
        return redirect(login)
    data={'result':''}
    if request.method=="POST":
        a=request.POST["cgid"]
        b=request.POST["pname"]
        c=request.POST["price"]
        d=request.POST["descp"]
        obj=Product(cgid=a,pname=b,price=c,descp=d)
        obj.save()
        messages.success(request,"Product Added successfully")
    data["result"]=Category.objects.all()
    return render(request,"add_product.html",data)
    
def view_category(request):
    if not "uid" in request.session:
        return redirect(login)
    data={'result':''}
    if request.method=="POST":
        a=request.POST["cgname"]
        obj=Category(cgname=a)
        obj.save()
    data["result"]=Category.objects.all()
    return render(request,"view_category.html",data)
    
def view_product(request):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    data["result"]=Product.objects.raw("select * from tbl_product p inner join tbl_cate c on p.cgid=c.cgid")
    return render(request,"view_product.html",data)
        
def edit_category(request,id):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    if request.method=="POST":
        a=request.POST["cgname"]
        obj=Category.objects.get(cgid=id)
        obj.cgname=a
        obj.save()
        messages.success(request,"Category Edited successfully")
    data["result"]=Category.objects.get(cgid=id)
    return render(request,"edit_category.html",data)    

def delete_category(request,id):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    messages.success(request,"Category Deleted successfully")
    data["record"]=Category.objects.get(cgid=id).delete()
    return redirect(view_category)
    
def edit_product(request,id):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    if request.method=="POST":
        a=request.POST["cgid"]
        b=request.POST["pname"]
        c=request.POST["price"]
        d=request.POST["descp"]
        obj=Product.objects.get(pid=id)
        obj.cgid=a
        obj.pname=b
        obj.price=c
        obj.descp=d
        obj.save()
        messages.success(request,"Product Edited successfully")
    data["record"]=Product.objects.get(pid=id)
    data["result"]=Category.objects.all()
    data["pid"]=id
    return render(request,"edit_product.html",data)

import random
def edit_image(request,id):
    if not "uid" in request.session:
        return redirect(login)
    data = {}
    data["media_url"] = settings.MEDIA_URL
    data["pid"] = id
    if request.method == "POST":
        filename = request.FILES["pimage"].name
        if allowed_extensions(filename):
            filename = str(random.randint(100000,1000000))+"."+get_extensions(filename)
            save_path = os.path.join(settings.MEDIA_ROOT, 'uploads',filename)
            path = default_storage.save(save_path, request.FILES['pimage'])
            obj=Image.objects.create(pid=id,image=filename)
            obj.save()
            messages.success(request,"Image Added Successfully.")
            data["record"]=Image.objects.filter(Q(pid=id))
        else:
            print("Invalid")
    data["record"]=Image.objects.filter(Q(pid=id))
    for i,row in enumerate(data["record"]):
        row.image = os.path.join(settings.MEDIA_URL,'uploads',row.image)
    return render(request,"edit_image.html",data)    
    
def delete_product(request,id):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    messages.success(request,"Product Deleted successfully")
    data["record"]=Product.objects.get(pid=id).delete()
    return redirect(view_product)

def delete_image(request,id,pid):
    if not "uid" in request.session:
        return redirect(login)
    data={}
    row = Image.objects.get(id=id)
    os.remove(os.path.join(settings.MEDIA_ROOT,'uploads',row.image))
    messages.success(request,"Image Deleted successfully")
    data["record"]=Image.objects.get(id=id).delete()
    return redirect("edit_image",pid)




















    