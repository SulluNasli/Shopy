from django.shortcuts import render,redirect
from pyexpat.errors import messages
from .models import *

# Create your views here.
def home(request):
    trending_products=Product.objects.filter(trending=1)
    context={"trending_products":trending_products}
    return render(request,"store/home.html",context)
#
def collections(request):
    category=Catagory.objects.filter(status=0)
    context={'category':category}
    return render(request,'store/collections.html',context)

def collectionview(request,slug):
    if (Catagory.objects.filter(slug=slug,status=0)):
        products=Product.objects.filter(category__slug=slug )
        category=Catagory.objects.filter(slug=slug).first()
        context={'products':products,'category':category}
        return render(request,'store/products/home.html',context)
    else:
        messages.warning(request,'No such category')
        return redirect('collections')

def productview(request,cata_slug,pdt_slug):
    if Catagory.objects.filter(slug=cata_slug, status=0).exists():
        if Product.objects.filter(slug=pdt_slug, status=0).exists():
            products=Product.objects.filter(slug=pdt_slug).first()
            context = {'products': products}
        else:
            messages.error(request, 'No such product found')
            return redirect('collections')
    else:
        messages.error(request, 'No such catagory found')
        return redirect('collections')
    return render(request, 'store/products/view.html', context)