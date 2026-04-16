from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def post_list(request):
    return render(request, 'posts/post_list.html')

def post_create(request):
    return render(request, 'posts/post_create.html') 
