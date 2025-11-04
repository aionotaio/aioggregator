import os
from celery import Celery
from django.conf import settings


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aioggregator.settings')

app = Celery('aioggregator', broker=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/1" )
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
