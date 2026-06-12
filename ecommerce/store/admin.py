

# Register your models here.
from django.contrib import admin
from .models import Product

admin.site.register(Product)

admin.site.site_header = "TechMart Admin Panel"
admin.site.site_title = "TechMart"
admin.site.index_title = "Welcome to TechMart Dashboard"