from django.shortcuts import render
from posts.models import Post  

def home_view(request):
    posts = Post.objects.order_by('-created_at')  
    return render(request, 'pages/home.html', {'posts': posts})
