from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from taggit.models import Tag

from .models import Post


def post_list(request, tag_slug=None):
    post_list = Post.objects.all()

    tag = None
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        post_list = post_list.filter(tags__in=[tag])

    paginator = Paginator(post_list, 3)
    page_number = request.GET.get('page', 1)
    try:
        posts = paginator.page(page_number)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        posts = paginator.page(1)
        
    return render(request,
        'blog/post/list.html',
        {
            'posts': posts,
            'tag': tag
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
