from django.shortcuts import render,redirect,get_object_or_404
from .models import Post

from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

from django.contrib import messages
# Create your views here.

def home(request):
    posts=Post.objects.all()
    return render(request,'home.html',{'posts':posts})


def create(request):
    if request.method=='POST':
        title=request.POST.get('title')
        content=request.POST.get('content')
        image=request.FILES.get('image')

        Post.objects.create(title=title,content=content,image=image)
        return redirect('home') 
    return render(request,'create.html')

def update(request,id):
    post=get_object_or_404(Post,id=id)
    if request.method=='POST':
        post.title=request.POST.get('title')
        post.content=request.POST.get('content')
        if request.FILES.get('image'):
            post.image=request.FILES.get('image')
        post.save()
        return redirect('home') 
    return render(request,'update.html',{'post':post})

def delete(request, id):
    obj = get_object_or_404(Post, id=id)
    obj.delete()
    return redirect(home) 

def details(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'details.html', {'post': post})

def search(request):
    posts=Post.objects.all()
    if request.GET.get('search'):
        posts=posts.filter(title__icontains=request.GET.get('search'))
    return render(request,'home.html',{'posts':posts})


def register(request):
    if request.method=='POST':
        firstname=request.POST.get('firstname')
        lastname=request.POST.get('lastname')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'error':'User name is already exists'})
        user=User.objects.create_user(
            username=username,first_name=firstname,last_name=lastname,password=password
        )
        return redirect('/register/')
    return render(request,'register.html')

def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if not User.objects.filter(username=username).exists():
            messages.error(request,'username does not exists')
            return redirect('user_login')
        user=authenticate(username=username,password=password)
        if user is None:
            messages.error(request,'invalied password')
            return redirect(user_login)
        else:
            login(request,user)
            return redirect(home)
    return render(request,'login.html')

def user_logout(request):
    logout(request)
    return redirect(user_login)

def forget_password(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        user=User.objects.filter(username=username).first()
        if not user:
            return render(request,'forgot.html',{'error':'User not found'})
        if password != confirm_password:
            return render(request,'forgot.html',{'error':'password does not match'})
        user.set_password(password)
        user.save()
        return redirect('/login/')
    return render(request,'forgot.html')