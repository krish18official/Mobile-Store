from django.shortcuts import render,redirect
from .models import Customer,Order,Product,Category
from .forms import SignupForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.db.models import Q


def Register(request):

    if request.method == 'POST':

        form = SignupForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request,'Registerd Successfully...')
            return redirect('Login')
    else:
        form = SignupForm()
        return render(request,'signup.html',{'form':form})
    
def Login(request):
    
    if request.method == 'POST':
        Name = request.POST.get("username")
        Password = request.POST.get("password")

        user = authenticate(request,username=Name,password=Password)

        if user:
            login(request,user)
            messages.success(request,'You have logged in Successfully...')
            return render(request,'index.html',{'name':user.username})
            
        else:
            messages.error(request,'Invalid User Please try again')
            return redirect('Login')
        
    return render(request,'login.html')

def Home(request):
    if request.method == "POST":
        search = request.POST.get("search")
        data = Category.objects.filter(Q(name=search))
        print(data)
        if data:
            for i in data:
                name=i.name 
            return redirect(name)
        else:
            messages.error(request,"Incorrect keyword")
            return redirect("Home")

    return render(request,'index.html')

def Logout(request):

    logout(request)
    return redirect('Login')

def Products(request):
    if request.method == "POST":
        search = request.POST.get("search")
        data = Category.objects.filter(Q(name=search))
        print(data)
        if data:
            for i in data:
                name=i.name 
            return redirect(name)
        else:
            messages.error(request,"Incorrect keyword")
            return redirect("Home")
    products = Product.objects.all()


    return render(request,'product.html',{'products':products})

def View(request,id):
    if request.method == "POST":
        search = request.POST.get("search")
        data = Category.objects.filter(Q(name=search))
        print(data)
        if data:
            for i in data:
                name=i.name 
            return redirect(name)
        else:
            messages.error(request,"Incorrect keyword")
            return redirect("Home")
    product = Product.objects.get(id=id)

    return render(request,'view.html',{'product':product})


def Action(request):
    if request.method == "POST":
        quantity = int(request.POST.get("quantity"))
        action = request.POST.get("action")
        id = int(request.POST.get("product_id"))

        if action == "cart":
            carts = Cart.objects.get(id=id)
            carts.quantity += quantity
            carts.save()
            
            return redirect('Cart',id=id,quantity=quantity)

        elif action == "buy":
            orders = Order.objects.get(id=id)
            orders.quantity += quantity
            orders.save()
            
            return redirect('')

    return render(request, 'product.html')




def Iphone(request):
    category = Category.objects.get(name="Iphone")
    product = Product.objects.filter(category=category)
    return render(request,'product.html',{'products':product})

def samsung(request):
    category = Category.objects.get(name="samsung")
    product = Product.objects.filter(category=category)
    return render(request,'product.html',{'products':product})

def oppo(request):
    category = Category.objects.get(name="oppo")
    product = Product.objects.filter(category=category)
    return render(request,'product.html',{'products':product})

def vivo(request):
    category = Category.objects.get(name="vivo")
    product = Product.objects.filter(category=category)
    return render(request,'product.html',{'products':product})

def mi(request):
    category = Category.objects.get(name="mi")
    product = Product.objects.filter(category=category)
    return render(request,'product.html',{'products':product})
