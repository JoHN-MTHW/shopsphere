from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from base.models import CartModel
from base.views import cart_count
# Create your views here.
def login_(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=authenticate(username=username,password=password)
        if u:
            login(request,u)
            return redirect('home')
    return render(request, 'login_.html', {'login_': True})


def register(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('Confirm')
        username = request.POST.get('username', '').strip()

        if User.objects.filter(username=username).exists():
             return render(request, 'register.html', {'username_exist': True, 'login_': True})

        if password != confirm_password:
            return render(request, 'register.html', {'password_mismatch': True, 'login_': True})
        if len(password) < 8:
            return render(request, 'register.html', {'password_invalid': True, 'login_': True})
        if not any(c.isupper() for c in password):
            return render(request, 'register.html', {'password_invalid': True, 'login_': True})
        if not any(c.isdigit() for c in password):
            return render(request, 'register.html', {'password_invalid': True, 'login_': True})
        special_chars = "!@#$%^&*()"
        if not any(c in special_chars for c in password):
            return render(request, 'register.html', {'password_invalid': True, 'login_': True})

        u = User.objects.create(
            first_name=request.POST.get('first_name', '').strip(),
            last_name=request.POST.get('last_name', '').strip(),
            username=username,
            email=request.POST.get('email_', '').strip(),
        )
        u.set_password(password)
        u.save()
        return redirect('login_')
    return render(request, 'register.html', {'login_': True})


def logout_(request):
    logout(request)
    return redirect('login_')


def profile(request):
    return render(request,'profile.html',{'profile':True,'cart_count':cart_count(request)})