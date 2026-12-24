from django.shortcuts import render
from .models import ShippingAddress

# Create your views here.
def checkout(request):
    
    if request.user.is_authenticated:
        
        try:
            shipping_address = ShippingAddress.objects.get(user=request.user.id)
            context = {"shipping": shipping_address}
            
            return render(request, "payment/checkout.html", context=context)
        except:
            return render(request, "payment/checkout.html")
        
    return render(request, "payment/checkout.html")

def complete_order(request):

    if request.post.get("action") == "post":
        name = request.POST.get("name")
        email = request.POST.get("email")
        address1 = request.POST.get("address1")
        address2 = request.POST.get("address2")
        city = request.POSt.get("city")
        
        state = request.POST.get("state")
        zipcode = request.POST.get("zipcode")

def payment_success(request):
    
    return render(request, "payment/payment-success.html")

def payment_failed(request):
    
    return render(request, "payment/payment-failed.html")