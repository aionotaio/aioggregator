from django.db import models
from django.utils import timezone
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from taggit.managers import TaggableManager


class Post(models.Model):
    tags = TaggableManager()

    name = models.CharField(_('name'), max_length=100, db_index=True)
    slug = models.SlugField(_('slug'), max_length=100, unique=True)
    body = models.TextField(_('body'))

    publish_at = models.DateTimeField(_('publish at'), default=timezone.now)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    class Meta:
        ordering = ['-publish_at']

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[self.slug])

    def __str__(self) -> str:
        return self.name
