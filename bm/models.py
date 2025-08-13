from django.db import models

# Create your models here.
class Supplier(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)


    def __str__(self):
        return self.name

class Supplierinvoice(models.Model):
    image = models.FileField(upload_to='images/')
    supplier_name = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='supplier_name', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.image.name}'
    
class Customer(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name
class Measurement(models.Model):
    name_customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='measurement_customer', null=True, blank=True)
    length = models.FloatField(null = True, blank = True)
    chest_1 = models.FloatField(null = True, blank = True)
    chest_2 = models.FloatField(null = True, blank = True)
    waist = models.FloatField(null = True, blank = True)
    hip = models.FloatField(null = True, blank = True)
    teera = models.FloatField(null = True, blank = True)
    neck_front = models.FloatField(null = True, blank = True)
    neck_back = models.FloatField(null = True, blank = True)
    sleeves_length1 = models.FloatField(null = True, blank = True)
    sleeves_length2 = models.FloatField(null = True, blank = True)
    sleeves_mori1 = models.FloatField(null = True, blank = True)
    sleeves_mori2 = models.FloatField(null = True, blank = True)
    pant_length = models.FloatField(null = True, blank = True)
    pant_waist = models.FloatField(null = True, blank = True)
    pant_thigh = models.FloatField(null = True, blank = True)
    pant_poncha = models.FloatField(null = True, blank = True)
    
    def __str__(self):
        return self.name_customer.name