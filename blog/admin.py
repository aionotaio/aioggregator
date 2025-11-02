from django.contrib import admin
from .models import Post, Category


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['category', 'name', 'slug', 'publish_at']
    list_filter = ['category', 'created_at', 'publish_at']
    search_fields = ['name', 'body']
    date_hierarchy = 'publish_at'
    ordering = ['publish_at']
    prepopulated_fields = {
        'slug': ('name',)
    }


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {
        'slug': ('name',)
    }
