from tree_menu.models import Menu, MenuItem

"""
Скрипт для заполнения базы данных тестовыми данными меню.
Запуск: python manage.py shell < init_menu_data.py
"""

MenuItem.objects.all().delete()
Menu.objects.all().delete()

main_menu = Menu.objects.create(name="main_menu", description="Главное меню сайта")
home = MenuItem.objects.create(
    menu=main_menu, title="Главная", named_url="tree_menu:home", order=1
)

about = MenuItem.objects.create(
    menu=main_menu, title="О компании", url="/about/", order=2
)

products = MenuItem.objects.create(
    menu=main_menu, title="Продукты", url="/products/", order=3
)

services = MenuItem.objects.create(
    menu=main_menu, title="Услуги", url="/services/", order=4
)

contacts = MenuItem.objects.create(
    menu=main_menu, title="Контакты", url="/contacts/", order=5
)

about_history = MenuItem.objects.create(
    menu=main_menu, parent=about, title="История", url="/about/history/", order=1
)

about_team = MenuItem.objects.create(
    menu=main_menu, parent=about, title="Команда", url="/about/team/", order=2
)

about_awards = MenuItem.objects.create(
    menu=main_menu, parent=about, title="Награды", url="/about/awards/", order=3
)

products_software = MenuItem.objects.create(
    menu=main_menu,
    parent=products,
    title="Программное обеспечение",
    url="/products/software/",
    order=1,
)

products_hardware = MenuItem.objects.create(
    menu=main_menu,
    parent=products,
    title="Оборудование",
    url="/products/hardware/",
    order=2,
)

software_web = MenuItem.objects.create(
    menu=main_menu,
    parent=products_software,
    title="Веб-приложения",
    url="/products/software/web/",
    order=1,
)

software_mobile = MenuItem.objects.create(
    menu=main_menu,
    parent=products_software,
    title="Мобильные приложения",
    url="/products/software/mobile/",
    order=2,
)

software_desktop = MenuItem.objects.create(
    menu=main_menu,
    parent=products_software,
    title="Десктоп приложения",
    url="/products/software/desktop/",
    order=3,
)

services_consulting = MenuItem.objects.create(
    menu=main_menu,
    parent=services,
    title="Консалтинг",
    url="/services/consulting/",
    order=1,
)

services_development = MenuItem.objects.create(
    menu=main_menu,
    parent=services,
    title="Разработка",
    url="/services/development/",
    order=2,
)

services_support = MenuItem.objects.create(
    menu=main_menu,
    parent=services,
    title="Поддержка",
    url="/services/support/",
    order=3,
)

contacts_office = MenuItem.objects.create(
    menu=main_menu, parent=contacts, title="Офисы", url="/contacts/offices/", order=1
)

contacts_feedback = MenuItem.objects.create(
    menu=main_menu,
    parent=contacts,
    title="Обратная связь",
    url="/contacts/feedback/",
    order=2,
)

print(f"Создано пунктов меню: {MenuItem.objects.count()}")
print("\nСтруктура меню:")
print("- Главная")
print("- О компании")
print("  - История")
print("  - Команда")
print("  - Награды")
print("- Продукты")
print("  - Программное обеспечение")
print("    - Веб-приложения")
print("    - Мобильные приложения")
print("    - Десктоп приложения")
print("  - Оборудование")
print("- Услуги")
print("  - Консалтинг")
print("  - Разработка")
print("  - Поддержка")
print("- Контакты")
print("  - Офисы")
print("  - Обратная связь")
