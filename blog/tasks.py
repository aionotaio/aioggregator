import requests
from celery import shared_task
from django.conf import settings


@shared_task(autoretry_for=(Exception,), max_retries=3, default_retry_delay=30)
def send_telegram_message(text: str) -> bool:
    url = f'https://api.telegram.org/bot{settings.TG_BOT_TOKEN}/sendMessage'

    payload = {
        'chat_id': settings.TG_CHAT_ID,
        'text': text
    }

    response = requests.post(url, data=payload)
    if response.status_code == 200:
        return True
    else:
        raise Exception
