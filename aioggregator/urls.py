from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from django.conf import settings


base_urls = [
    path('admin/', admin.site.urls),
    path('rosetta/', include('rosetta.urls')),
    path('blog/', include('blog.urls', namespace='blog')),
]

main_url = [path('', include('main.urls', namespace='main'))]

if settings.ENV_DEBUG:
    base_urls.append(path('__debug__/', include('debug_toolbar.urls')))

# Формируем urlpatterns
urlpatterns = i18n_patterns(
    *base_urls,
    *main_url
)