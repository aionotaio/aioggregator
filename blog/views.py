import redis
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.core.cache import cache
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from taggit.models import Tag
from django.conf import settings

from .models import Post
from .forms import SearchForm
from .tasks import send_telegram_message


r = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=0)


def post_list(request, tag_slug=None):
    language = request.LANGUAGE_CODE
    
    posts = cache.get(f'all_{language}_posts')
    if not posts:
        posts = Post.objects.all() 
        cache.set(f'all_{language}_posts', posts)
	
    tag = None
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        key = f'tag_{tag.id}_{language}_posts' # pyright: ignore[reportAttributeAccessIssue]
        tagged_posts = cache.get(key)
        if not tagged_posts:
            tagged_posts = posts.filter(tags__in=[tag])
            cache.set(key, tagged_posts)
        posts = tagged_posts
            
    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page', 1)
    try:
        post_list = paginator.page(page_number)
    except EmptyPage:
        post_list = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        post_list = paginator.page(1)
        
    return render(request,
        'blog/post/list.html',
        {
            'posts': post_list,
            'tag': tag
        }
    )

def post_detail(request, slug):
    def is_power_of_10(n: int) -> bool:
        if n <= 0:
            return False
        while n % 10 == 0:
            n //= 10
        return n == 1
    
    language = request.LANGUAGE_CODE

    post = get_object_or_404(Post, translations__language_code=language, translations__slug=slug)
    total_views = r.incr(f'post:{post.id}:views')  # pyright: ignore[reportAttributeAccessIssue]
    r.zincrby('post_ranking', 1, post.id) # pyright: ignore[reportAttributeAccessIssue]

    if is_power_of_10(total_views): # pyright: ignore[reportArgumentType]
        text = f"Пост '{post.name}' набрал {total_views} просмотров!" # pyright: ignore[reportAttributeAccessIssue]
        send_telegram_message.delay(text) # pyright: ignore[reportCallIssue]

    return render(request,
        'blog/post/detail.html',
        { 
            'post': post,
            'total_views': total_views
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
			search_vector = SearchVector('translations__name', weight='A') + SearchVector('translations__body', weight='B')
			search_query = SearchQuery(query)
			
			results = Post.objects.annotate(search=search_vector, rank=SearchRank(search_vector, search_query)).filter(rank__gte=0.3).distinct().order_by('-rank')
	
	return render(request,
		'blog/post/search.html',
		{
			'form': form,
			'query': query,
			'results': results
		}
	)
