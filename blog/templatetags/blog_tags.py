import markdown
from django import template
from django.utils.safestring import mark_safe

from ..models import Post
from ..views import r


register = template.Library()


@register.filter(name='markdown')
def markdown_format(text):
	return mark_safe(markdown.markdown(text))

@register.simple_tag
def total_posts():
    return Post.objects.count()

@register.inclusion_tag('blog/post/latest_posts.html')
def show_latest_posts(count=3):
    latest_posts = Post.objects.order_by('-publish_at')[:count]
    return {'latest_posts': latest_posts}

@register.inclusion_tag('blog/post/most_viewed_posts.html')
def show_most_viewed_posts(count=3):
    post_ranking = r.zrange('post_ranking', 0, -1, desc=True)[:count]  # pyright: ignore[reportIndexIssue]
    post_ranking_ids = [int(id) for id in post_ranking]
    most_viewed = list(Post.objects.filter(id__in=post_ranking_ids))
    most_viewed.sort(key=lambda x: post_ranking_ids.index(x.id)) # pyright: ignore[reportAttributeAccessIssue]
	
    return {'most_viewed': most_viewed}
