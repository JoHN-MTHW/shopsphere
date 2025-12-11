from django.shortcuts import render,redirect
from . models import Products, category , CartModel
from django.db.models import Q

# Create your views here.

def home(request):

    trend = False
    offer = False
    if 'q' in request.GET and request.GET['q'].strip():
        q = request.GET['q'].strip()
        # Search in category name OR product name OR description
        categories = category.objects.filter(category_name__icontains=q)
        All_products = Products.objects.filter(
            Q(product_category__in=categories) | 
            Q(product_name__icontains=q) | 
            Q(product_desc__icontains=q)
        ).distinct()
    elif 'cat' in request.GET:
        cat = category.objects.filter(category_name=request.GET['cat']).first()
        if cat:
            All_products = Products.objects.filter(product_category=cat)
        else:
            All_products = Products.objects.none()
    elif 'trending' in request.GET:
        All_products = Products.objects.filter(trending=True)
        trend = True
    elif 'offer' in request.GET:
        All_products = Products.objects.filter(offers=True)
        offer = True
    else:
        All_products = Products.objects.all()
    All_category = category.objects.all()
    context = {'data':All_products,'category': All_category,'trend':trend,'offer':offer,'all_products':True,'cart_count':cart_count(request)}
    return render(request,'home.html',context)

def cart(request):
    
    cart_products = CartModel.objects.filter(host=request.user)
    totalamount = 0 
    for i in cart_products:
        totalamount+=i.total_price

    return render(request,'cart.html',{'cart_products':cart_products,'total_amount':totalamount,'cart':True,'cart_count':cart_count(request)})

def add_cart(request,pk):
    pro = get_object_or_404(Products, id=pk)
    # Using filter().first() instead of try/except block for checking existence
    c = CartModel.objects.filter(product_name=pro.product_name, host=request.user).first()
    
    if c:
        c.quantity+=1
        c.total_price+=c.product_price
        c.save()
        return redirect('cart')
    else:
        CartModel.objects.create(
                                 product_category=pro.product_category,
                                 product_name=pro.product_name,
                                 product_price=pro.product_price,
                                 product_desc=pro.product_desc,
                                 quantity = 1,
                                 total_price=pro.product_price,host=request.user)
        return redirect('cart')
        


def add(request):
    if request.method == 'POST':
        product_name = request.POST['product_name']
        product_description = request.POST['product_description']
        product_category_id = request.POST['product_category']
        product_price = request.POST['product_price']
        product_image = request.FILES.get('product_image','default.webp')
        print(product_category_id,product_description,product_image,product_name,product_price)
        product_category = category.objects.get(id=product_category_id)
        Products.objects.create(product_name=product_name,product_price=product_price,product_desc=product_description,product_category=product_category, product_image=product_image)
        return redirect('home')
    categories = category.objects.all()
    context = {'categories': categories}
    return render(request,'add.html', context)

def cart_count(request):
    try:
        return CartModel.objects.filter(host=request.user).count()
    except:
        return None