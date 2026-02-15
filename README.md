# Туду Лист, на Django

![Превью](images/Скриншот.png)

## 📚 О проекте

Небольшое веб-приложение Туду Лист на Django 5.2.9 с SQLite.  
Python 3.14.0, pip 25.2.

```bash
🚀 Установка и запуск проекта

1. Клонирование проекта
   git clone https://github.com/sashulyaa29/django-todo
   cd django-todo

2. Создание и активация виртуального окружения
   python -m venv my_env

   • Windows:     my_env\Scripts\activate
   • Linux/macOS: source my_env/bin/activate

3. Установка зависимостей
   pip install -r requirements.txt

4. Применение миграций
   python manage.py migrate

5. Если что, по желанию вы можете создать админку..
   Создание суперпользователя (админки)
   python manage.py createsuperuser

6. Запуск сервера разработки
   python manage.py runserver

   Теперь проект доступен по адресу:
   http://127.0.0.1:8000/

   Админ-панель:
   http://127.0.0.1:8000/admin

   ✔️ Готово
   Ваше Django-приложение успешно запущено.
```