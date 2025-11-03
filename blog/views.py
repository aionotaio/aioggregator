from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank, TrigramSimilarity
from taggit.models import Tag

from .models import Post
from .forms import SearchForm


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

def post_search(request):
	form = SearchForm()
	query = None
	results = []
	
	if 'query' in request.GET:
		form = SearchForm(request.GET)
		if form.is_valid():
			query = form.cleaned_data['query']
			search_vector = SearchVector('name', weight='A') + SearchVector('body', weight='B')
			search_query = SearchQuery(query)
			
			results = Post.objects.annotate(search=search_vector, rank=SearchRank(search_vector, search_query)).filter(rank__gte=0.3).order_by('-rank')
	
	return render(request,
		'blog/post/search.html',
		{
			'form': form,
			'query': query,
			'results': results
		}
	)
