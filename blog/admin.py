import csv
import datetime

from django.contrib import admin
from django.http import HttpResponse
from parler.admin import TranslatableAdmin

from .models import Post


def export_to_csv(modeladmin, request, queryset):
	opts = modeladmin.model._meta
	content_disposition = f'attachment; filename={opts.verbose_name}.csv'
	
	response = HttpResponse(content_type='text/csv')
	response['Content-Disposition'] = content_disposition
	
	writer = csv.writer(response)
	
	fields = [field for field in opts.get_fields() if not field.many_to_many and not field.one_to_many]
	
	writer.writerow([field.verbose_name for field in fields])
	for obj in queryset:
		data_row = []
		for field in fields:
			value = getattr(obj, field.name)
			if isinstance(value, datetime.datetime):
				value = value.strftime('%d/%m/%Y')
			data_row.append(value)
		writer.writerow(data_row)
	return response

export_to_csv.short_description = 'Export to CSV' # pyright: ignore[reportFunctionMemberAccess]


@admin.register(Post)
class PostAdmin(TranslatableAdmin):
    list_display = ['name', 'slug', 'publish_at']
    list_filter = ['created_at', 'publish_at']
    search_fields = ['name', 'body']
    date_hierarchy = 'publish_at'
    ordering = ['publish_at']

    actions = [export_to_csv]

    def get_prepopulated_fields(self, request, obj=None):
        return {'slug': ('name',)}
