# Домашнее задание: Введение в Django

Проект создан командой `django-admin startproject config`,
внутри — два приложения:

- `workplaces` — информация о рабочих местах;
- `employees` — информация о сотрудниках.

Оба приложения зарегистрированы в `INSTALLED_APPS` в `config/settings.py`.
Зависимости зафиксированы в `requirements.txt`.

## Запуск

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Форматирование

```bash
black .
isort .
```
