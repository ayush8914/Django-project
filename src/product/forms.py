# import form class from django
from django import forms

# import GeeksModel from models.py
from .models import Product,ProductImages

# create a ModelForm
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "__all__"
    
    def __init__(self, *args, **kwargs):
        super(ProductForm, self).__init__(*args, **kwargs)
        instance = getattr(self, 'Not_for_user', None)
        self.fields['Not_for_user'].required = False
        self.fields['Not_for_user'].widget.attrs['disabled'] = 'disabled'

	

class ProductImagesForm(forms.ModelForm):
    
    class Meta:
            model = ProductImages
            fields = "__all__"
            
    