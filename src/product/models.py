
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.text import slugify
# Create your models here.

class Product(models.Model):
    CONDITION_TYPE = (
        ("New" , "New"),
        ("Used", "Used")
    )
    ## contains all the product info
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE,blank=True,null=True)
    description = models.TextField(max_length=500)
    condition = models.CharField(max_length=100, choices=CONDITION_TYPE)
    category = models.ForeignKey('Category',on_delete=models.SET_NULL,null=True)
    Brand = models.ForeignKey('Brand',on_delete=models.SET_NULL,null=True)
    price = models.DecimalField(max_digits=7,decimal_places=2)
    Not_for_user =  models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    email =models.EmailField(default="abc@gmail.com",max_length=25)
    image = models.ImageField(upload_to='main_product/', blank=True, null=True)
    created = models.DateTimeField(default=timezone.now)
    slug = models.SlugField(blank=True,null=True)
    
     
    def save(self,*args, **kwargs):
       if not self.slug and self.name :
           self.Not_for_user = self.price*100
           self.slug = slugify(self.name)
           
       super(Product,self).save(*args,**kwargs)
       
             
    def __str__(self):
        #to see product name in admin site
        return self.name
    
class Category(models.Model):
        ##for product category
        
        category_name = models.CharField(max_length=50)
        image = models.ImageField(upload_to='category/',blank=True, null=True)
        slug = models.SlugField(blank=True,null=True)
        
      
    
        def save(self,*args, **kwargs):
           if not self.slug and self.category_name :
            self.slug = slugify(self.category_name)
            super(Category,self).save(*args,**kwargs)
       
        class Meta:
            verbose_name = 'category'
            verbose_name_plural = 'categories'
            
        def __str__(self):
        #to see product name in admin site
          return self.category_name
      
class Brand(models.Model):
        ##for product brand
        
        brand_name = models.CharField(max_length=50)
        # image = models.ImageField(upload_to='products/',blank=True, null=True)
        
        class Meta:
            verbose_name = 'brand'
            verbose_name_plural = 'brands'
            
        def __str__(self):
        #to see product name in admin site
          return self.brand_name
      
class ProductImages(models.Model):
        ##for product brand
        
        product = models.ForeignKey(Product,on_delete=models.CASCADE,blank=True,null=True)
        image = models.ImageField(upload_to='products/',blank=True,null=True)
        
        def __str__(self):
        #to see product name in admin site
          return self.product.name
      
        class Meta:
            verbose_name = 'Product Image'
            verbose_name_plural = 'Product Images'
            
      
class Order(models.Model):
        ##for product brand
        product = models.ForeignKey(Product,on_delete=models.CASCADE,blank=True,null=True)
        Customer = models.ForeignKey(User, on_delete=models.CASCADE,blank=True,null=True)
        created = models.DateTimeField(default=timezone.now,null=True, blank=True)
                       
        def __str__(self):
        #to see product name in admin site
          return self.product.name +' ordered by user  ' + self.Customer.username
      
        class Meta:
            verbose_name = 'Order'
            verbose_name_plural = 'Orders'                  
