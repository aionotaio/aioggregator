from django.shortcuts import render, get_object_or_404
from .models import Post, Category


def post_list(request):
    posts = Post.objects.all()
    
    return render(request,
        'blog/post/list.html',
        {
            'posts': posts
        }
    )

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)

    return render(request,
        'blog/post/detail.html',
        {
            'post': post
        }
    )
