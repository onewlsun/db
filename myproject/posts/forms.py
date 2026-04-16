from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'short_description', 'content', 'image', 'status']
        
def form_valid(self, form):
    form.instance.author = self.request.user
    return super().form_valid(form)