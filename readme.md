«Как запустить Teamfinder?»
Автор - Алексеев Илья Александрович
Вариант проекта - 1 (templates_var1)

0. Клонируем проект с github
1. Виртуальное окружение: «python -m venv venv»
2. Активировать ВО: «venv\Scripts\activate»
3. Устанавливаем версии: «pip install -r requirements.txt»
4. Запускаем докер: «docker compose up -d»  
5. Устанавливаем миграции «python manage.py migrate»
6. Запускаем «python manage.py runserver»
7. Переходим на «http://localhost:8000» и радуемся :)

8. upd: "дополню про 4-й пункт. если зависло или изменили конфигурацию, 
можно использовать команду «docker compose down -v» и потом снова
использовать «docker compose up -d» (по сути, перезапускаем контейнер).


9. В проекте использовались - Django, PostgreSQL 16, Docker.