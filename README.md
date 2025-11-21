# Django Tree Menu

Приложение Django для создания древовидных меню с возможностью редактирования через админку.

## Установка

### 1. Создайте виртуальное окружение

```bash
cd menu_project
python3 -m venv venv
source venv/bin/activate  # На macOS/Linux
# или
venv\Scripts\activate  # На Windows
```

### 2. Установите зависимости

```bash
pip install -r requirements.txt
```

### 3. Выполните миграции

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Создайте суперпользователя

```bash
python manage.py createsuperuser
```

### 5. Заполните тестовыми данными

```bash
python manage.py shell < init_menu_data.py
```

### 6. Запустите сервер

```bash
python manage.py runserver
```

Откройте браузер: http://127.0.0.1:8000/

## Использование

### В шаблонах

```django
{% load menu_tags %}
{% draw_menu 'main_menu' %}
```

### Создание меню в админке

1. Перейдите в админку: http://127.0.0.1:8000/admin/
2. Войдите под созданным суперпользователем
3. Откройте раздел "Меню" → "Добавить меню"
4. Укажите название (например, `main_menu`)
5. Добавьте пункты меню через формы

### Структура моделей

**Menu** - Контейнер для пунктов меню
- `name` - Уникальное название для использования в template tag
- `description` - Описание меню

**MenuItem** - Пункт меню
- `menu` - Связь с меню
- `parent` - Родительский пункт для вложенности
- `title` - Название пункта
- `url` - Прямой URL (например: `/about/`)
- `named_url` - Named URL (например: `home`)
- `order` - Порядок сортировки

### Логика разворачивания

1. Определяется активный пункт по `request.path`
2. Строится цепочка от активного пункта до корня
3. Добавляются прямые дети активного пункта
4. Все элементы из этих множеств помечаются как `expanded`

### Используемые библиотеки

Только Django и язык Python.
