from django.contrib import admin

# Register your models here.
from .models import Supplierinvoice, Supplier, Customer, Measurement


admin.site.register(Supplierinvoice)
admin.site.register(Supplier)
admin.site.register(Customer)
admin.site.register(Measurement)