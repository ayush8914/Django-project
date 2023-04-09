from django.shortcuts import render,redirect
from .models import Product,ProductImages,Category,Order
from django.core.paginator import Paginator
from django.db.models import Count
from django.template import RequestContext
from django.db.models import Q
import razorpay
from .forms import ProductForm,ProductImagesForm
from django.urls import reverse
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def productlist(request , category_slug=None):
    category=None
    # print(request.user)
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
    paginator = Paginator(productlist, 2) # Show 2 products per page.
    page_number = request.GET.get('page')
    productlist = paginator.get_page(page_number)
    context ={'product_list' : productlist,'category_list': Categorylist,'category':category,'user':request.user} 
    return render(request,template,context) 



from django.conf import settings

@login_required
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
    request.session['product_dname'] = productdetail.name    
    template = 'Product/product_detail.html'  
    context ={'product_details' : productdetail,'product_images' : productimages , 'payment':payment,'user':request.user} 
    return render(request,template,context) 



@login_required
def postanad(request):
    context = {}
    initial_values = {'owner': request.user.pk} 
    form = ProductForm(request.POST or None, request.FILES or None, initial=initial_values)
    template = 'Product/post-ad.html'
    if form.is_valid():
        product = form.save(commit=False)
        product.owner = request.user
        request.session['product_name'] = product.name    
        product.save() 
        return redirect('/products/post-ad/addimages/')
    context['form'] = form
    return render(request, template, context)


@login_required
def addimages(request):
    context ={}
    name =request.session.get('product_name')
    initial_values = {'product': Product.objects.get(name=name)}
    form = ProductImagesForm(request.POST or None, request.FILES or None,initial=initial_values)
    template = 'Product/addimages.html'
    if form.is_valid():
       productimages =  form.save()
       productimages.product = Product.objects.get(name=name)
       productimages.save()
    #    ProductImagesForm(request.POST or None, request.FILES or None,initial=initial_values)
       return redirect('/products/post-ad/addimages/')
    #    return render(request,'Product/product_list.html')
    
    context['form']= ProductImagesForm(request.POST or None, request.FILES or None,initial=initial_values)
    return render(request, template, context)


@login_required
def success(request):
    Customer = request.user
    product = Product.objects.get(name=request.session.get('product_dname'))
    order = Order(product=product, Customer=Customer)
    order.save()
    return render(request,'Product/success.html')