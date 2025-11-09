# aioggregator - my own website

## About
- My own website with Blog app, nothing more

![Image](https://github.com/user-attachments/assets/d070cfc2-f16d-42a9-84bf-2bd995a22c93)

![Image](https://github.com/user-attachments/assets/4648d3bf-25d6-4b15-b535-a27549547fc9)

## Used tech stack
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=Python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=Django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=PostgreSQL&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-FF4438?style=for-the-badge&logo=Redis&logoColor=white)
![Celery](https://img.shields.io/badge/celery-37814A?style=for-the-badge&logo=celery&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/tailwindcss-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Flower](https://img.shields.io/badge/Flower-3DCD58?style=for-the-badge)
![Jinja2](https://img.shields.io/badge/jinja2-7E0C1B?style=for-the-badge&logo=jinja&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

### Follow: https://t.me/touchingcode

## Quick Start
- Initialize environment variables in the `.env.example` file and rename it just to `.env`

- Download Docker

- Use command below to start website:
```
docker compose up -d --build
```

## Environment variables
|Name|Description|
|---|---|
|POSTGRES_DB|PostgreSQL Database name|
|POSTGRES_USER|PostgreSQL username|
|POSTGRES_PASSWORD|PostgreSQL password|
|POSTGRES_HOST|PostgreSQL hostname (default is `postgres`)|
|POSTGRES_PORT|PostgreSQL port (default is `5432`)|
|REDIS_HOST|Redis hostname (default is `redis`)|
|REDIS_PORT|Redis port (default is `6379`)|
|TG_BOT_TOKEN|Your Telegram Bot API token for notifications|
|TG_CHAT_ID|Your Telegram chat id with Bot|
|DEBUG|Debug (default is `false`)|