from django.shortcuts import render, redirect
from .models import PaymentDetail
from .models import sellingdetails
from django.views.decorators.csrf import csrf_exempt


def login_page(request):
    return render(request,'login.html')

def forget_password(request):
    return render(request,'forgetpassword.html')

def dashboard(request):
    return render(request,'mydashboard.html')

def welcome(request):
    return render(request,'mywelcome.html')

def buy(request):
    return render(request,'buy.html')

@csrf_exempt
def sell(request):
    if request.method == 'POST':
        sellingdetails.objects.create(
            name = request.POST.get('name'),
            address = request.POST.get('address'),
            phone = request.POST.get('phone'),
            email = request.POST.get('email'),
            whatsappno = request.POST.get('whatsappno'),
            land_location = request.POST.get('land_location'),
            property_address = request.POST.get('property_address'),
        )
        return redirect('sell')
    return render(request,'sell.html')


@csrf_exempt
def payment(request):
    if request.method == 'post':
        PaymentDetail.objects.create(
            name           = request.post.get('name'),
            amount         = request.post.get('amount'),
            payment_method = request.post.get('payment_method'),
            card_number    = request.post.get('card_number', ''),
            expiry_date    = request.post.get('expiry_date', ''),
            cvv            = request.post.get('cvv', ''),
        )
        return redirect('payment')          # or a “success” page
    return render(request, 'payment.html')

# Create your views here.



