from django.shortcuts import render
from . import models
from PyPDF2 import PdfReader
from django.http import HttpResponse
import json
from . import forms
# Create your views here.

# Create a view function for the index page to upload the supplier file

def supplier_file_upload(request):
    supplier = models.Supplier.objects.all()
    if request.method == 'POST':
        if 'image' not in request.FILES:
            return render(request, 'bm/error.html', {'error': 'No image provided.'})

        image_file = request.FILES['image']
        # print(image_file)
        image_name = "images/"+image_file.name
        existing_image = models.Supplierinvoice.objects.filter(image=image_name)
        # print(existing_image[0])
        image_url = "uploads/" + existing_image[0].image.name
        supplier_name = request.POST.get('supplier_name')
        # print(image_url)
        if existing_image:
            return render(request, 'bm/error.html', {'error': 'Image already exists.'})
        else:
            
            name = models.Supplier.objects.get(name=supplier_name)
            # print(supplier_name)
            # img = models.Supplierinvoice(image=image_file, supplier_name = name)
            # img.save()
            
        json_data = {
            'image': image_url,
            'supplier_name': supplier_name,
            
        }    
        print(json_data)

        return HttpResponse("Supplier Invoice Uploaded Successfully")
    return render(request, 'bm/supplier_file_upload.html', {'supplier': supplier})

def measurement(request):
    if request.method == "POST":
        form = forms.MeasurementForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'bm/error.html', {'error': 'Custome data uploaded successfully.'})
    
    else:
        form = forms.MeasurementForm()
        return render(request, "bm/customer.html",
                      {
                          "form":form
                      })

def customer(request):
    
    if request.method == "POST":
        form = forms.CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'bm/error.html', {'error': 'Custome data uploaded successfully.'})
    
    else:
        form = forms.CustomerForm()
        return render(request, "bm/customer.html",
                      {
                          "form":form
                      })
        
def view_measurements(request):
    customer = models.Customer.objects.all().order_by('name')
    # print(customer)
    if request.method == "POST":
        # print(request.POST)
        customer_name = request.POST.get('customer_selected')
        # print(customer_name)
        measurements = models.Measurement.objects.filter(id = customer_name)
        return render(request, 'bm/view_measurements.html', {'measurements': measurements, 'customer': customer})
    # measurements = models.Measurement.objects.all()
    return render(request, 'bm/view_measurements.html', {'customer': customer})
        