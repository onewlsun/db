from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.views.generic import *
from django.contrib.auth.mixins import *
from .models import Post
from .forms import PostForm

class PostListView(ListView):
    model = Post
    template_name = 'post_list.html'
    context_object_name = 'posts'

class PostDetailView(DetailView):
    model = Post
    template_name = 'post_detail.html'

class PostCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'description', 'content', 'image', 'status']
    permission_required = 'app_name.add_post'
    success_url = reverse_lazy('post_list')

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'description', 'content', 'image', 'status']
    success_url = reverse_lazy('post_list')
    
    def test_func(self):
        post = self.get_object()
        return self.request.user.groups.filter(name='Администратор').exists() or post.author == self.request.user

class PostDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('post_list')
    permission_required = 'app_name.delete_post'
    
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

@login_required
@require_POST
def like_post(request, pk):
    if request.method == 'POST':
        post = Post.objects.get(pk=pk)
        post.likes += 1 
        post.save()
        return JsonResponse({'likes': post.likes})
    
from django.shortcuts import render

def home(request):
    return render(request, 'posts/home.html')

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)  
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()  
    return render(request, 'posts/post_create.html', {'form': form})

def post_list(request):
    return render(request, 'posts/post_list.html')