from django.shortcuts import render,redirect
from .models import Product,ProductImages,Category
from django.core.paginator import Paginator
from django.db.models import Count
from django.template import RequestContext
from django.db.models import Q
import razorpay
from .forms import ProductForm,ProductImagesForm

# Create your views here.

def productlist(request , category_slug=None):
    category=None
    # to retrive all products from database
    productlist = Product.objects.all()    
    # print(productlist)
   
    Categorylist = Category.objects.annotate(total_products=Count('product'))
    
    if category_slug :
        category = Category.objects.get(slug=category_slug)
        productlist = productlist.filter(category=category)
        
    search_query = request.GET.get('q')
    if search_query:
      productlist = productlist.filter(
          Q(name__icontains = search_query) |
          Q(description__icontains = search_query) |
          Q(condition__icontains = search_query) |
          Q(Brand__brand_name__icontains = search_query) |
          Q(category__category_name__icontains =search_query)
      )
    
    
    template = 'Product/product_list.html'  
    paginator = Paginator(productlist, 2) # Show 25 contacts per page.
    # paginate_by = 1
    page_number = request.GET.get('page')
    productlist = paginator.get_page(page_number)
    context ={'product_list' : productlist,'category_list': Categorylist,'category':category} 
    return render(request,template,context) 



from django.conf import settings
def productdetail(request,product_slug):
    print(product_slug)
    productdetail = Product.objects.get(slug=product_slug)  
    productimages = ProductImages.objects.filter(product=productdetail)
    # price = productdetail.price
    # productdetail.price = productdetail.price*100
    # print(productlist)
    client = razorpay.Client(auth = (settings.RAZORPAY_API_KEY,settings.RAZORPAY_API_SECRET_KEY))
    payment = client.order.create({'amount': 10000, 'currency':'INR','payment_capture':1})
    print(payment)
    template = 'Product/product_detail.html'  
    context ={'product_details' : productdetail,'product_images' : productimages , 'payment':payment} 
    return render(request,template,context) 


def postanad(request):
    context ={}
    form = ProductForm(request.POST or None, request.FILES or None)
    template = 'Product/post-ad.html'
    if form.is_valid():
        form.save()
        return  redirect('/products/post-ad/addimages/')
    context['form']= form
    return render(request, template, context)


def addimages(request):
    context ={}
    form = ProductImagesForm(request.POST or None, request.FILES or None)
    template = 'Product/addimages.html'
    if form.is_valid():
        form.save()
        # return render(request,'Product/product_list.html')
    context['form']= form
    return render(request, template, context)


