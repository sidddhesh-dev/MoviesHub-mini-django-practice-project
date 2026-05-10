from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

def user_register(request):
    if request.method=="POST":
        email=request.POST.get("email")
        username=request.POST.get("username")
        password=request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.warning(request,'username already taken')

        # if User.objects.filter(email=email).exist():
        #     messages.warning(request,'this email is already registered with us')

        User.objects.create_user(
            email=email,
            username=username,
            password=password
        )
        messages.success(request,'user added successfully')
        return redirect('login')

    return render(request,'register.html')


def user_login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")

        user=authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)
            messages.success(request,'user login successful')
            return redirect('home')
        else:
            messages.error(request,'invalid username or password')
            return redirect('login')

    return render(request,'login.html')

def logout_user(request):
    logout(request)
    return redirect('home')

