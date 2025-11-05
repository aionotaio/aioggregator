from django.db import models
from django.utils import timezone
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from taggit.managers import TaggableManager
from parler.models import TranslatableModel, TranslatedFields


class Post(TranslatableModel):
    tags = TaggableManager()
    
    translations = TranslatedFields(
        name = models.CharField(max_length=100, db_index=True),
        slug = models.SlugField(max_length=100, unique=True),
        body = models.TextField()
    )
    
    publish_at = models.DateTimeField(_('publish at'), default=timezone.now)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        ordering = ['-publish_at']

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[self.slug]) # pyright: ignore[reportAttributeAccessIssue]

    def __str__(self) -> str:
        return self.name # pyright: ignore[reportAttributeAccessIssue]
