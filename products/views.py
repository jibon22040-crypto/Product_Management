from django.shortcuts import render,redirect
from .models import Product_Model

# Create your views here.
def Home(req):
    return render(req,'home.html')

def Add_Product(req):
    if req.method == "POST":
        Name = req.POST.get('Name')
        Description = req.POST.get('Description')
        Price = req.POST.get('Price')
        Production_Date = req.POST.get('Production_Date')
        Image = req.FILES.get('Image')
        
        Product_Model.objects.create(
            Name = Name,
            Description = Description,
            Price = Price,
            Production_Date = Production_Date,
            Image = Image,
        )
        return redirect('Product_List')
    return render(req,'addproduct.html')

def Product_List(req):
    Product_Data = Product_Model.objects.all()
    
    return render(req,'productlist.html',{'product':Product_Data})

def Update_Product(req,id):
    Product_Data = Product_Model.objects.get(id=id)
    
    if req.method == "POST":
        Product_Data.Name = req.POST.get('Name')
        Product_Data.Description = req.POST.get('Description')
        Product_Data.Price = req.POST.get('Price')
        Product_Data.Production_Date = req.POST.get('Production_Date')
        if req.FILES.get('Image'):
            Product_Data.Image = req.FILES.get('Image')    
        Product_Data.save()
        
        return redirect('Product_List')
    return render(req,'updatelist.html',{'products':Product_Data})

def Delete_List(req,id):
    Product_Model.objects.get(id=id).delete()
    
    return redirect('Product_List')