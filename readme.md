# TeamFinder — платформа для поиска команды и совместной работы над проектами

**TeamFinder** — это веб-приложение, которое помогает разработчикам и энтузиастам находить единомышленников, создавать проекты и управлять ими. Сервис позволяет публиковать проекты, приглашать участников, отмечать избранное, вести профили пользователей и обмениваться ссылками на GitHub.

## Основные функции

- Регистрация и аутентификация пользователей (email + пароль)
- Создание, редактирование и закрытие проектов
- Просмотр списка проектов с пагинацией (12 проектов на страницу)
- Добавление проектов в избранное
- Участие в проектах других пользователей
- Личный кабинет с возможностью редактировать профиль, менять аватар, пароль, указывать GitHub, телефон и т.д.
- Поиск и фильтрация пользователей по различным критериям
- Административная панель для управления пользователями и проектами

## Технологический стек

- **Python 3.13** + **Django 5.2.4**
- **PostgreSQL 16** (в Docker-контейнере)
- **Docker** и **Docker Compose** для контейнеризации БД
- **Pillow** — обработка изображений (аватары)
- **python-decouple** — управление переменными окружения
- **pytest + pytest-django** — тестирование

## Требования к окружению

- Установленный **Docker** и **Docker Compose** (для запуска PostgreSQL)
- **Python 3.13** (или более новая версия)
- **Git**

## Развёртывание проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/a1exxi/team-finder-ad.git
cd team-finder
```

### 2. Создание и активация виртуального окружения

```bash
python -m venv venv
```

### Активация:
```bash
venv\Scripts\Activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения (.env)


```bash
cp .env_example .env
```

### Обязательные переменные (пример заполнения):

### DJANGO_SECRET_KEY=SECRET_KEY
### DJANGO_DEBUG=True

### POSTGRES_DB=team_finder
### POSTGRES_USER=team_finder
### POSTGRES_PASSWORD=team_finder
### POSTGRES_HOST=localhost
### POSTGRES_PORT=5436

### ALLOWED_HOSTS=localhost,127.0.0.1

### Генерацию SECRET_KEY можно выполнить командой:
```bash
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 5. Запуск контейнера PostgreSQL
```bash
docker compose up -d
```

### Проверьте, что контейнер запущен:
```bash
docker ps
```

### Если нужно перезапустить контейнер после изменения конфигурации:
```bash
docker compose down -v
docker compose up -d
```

### 6. Применение миграций
```bash
python manage.py migrate
```
### 7. Создание суперпользователя (для доступа в админку)
```bash
python manage.py createsuperuser
```
### 8. Запуск сервера разработки
```bash
python manage.py runserver
```

### После этого откройте в браузере: http://localhost:8000

### 9. Остановка проекта
### Остановить сервер Django: Ctrl+C
### Остановить контейнер PostgreSQL:
```bashnode -v
docker compose down -v
```
