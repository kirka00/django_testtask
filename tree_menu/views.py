from django.shortcuts import render


def home(request):
    """Главная страница"""
    return render(request, "tree_menu/home.html")


def page(request, path):
    """Cтраница для демонстрации меню"""
    segments = path.rstrip("/").split("/")
    title = segments[-1].replace("-", " ").title()
    breadcrumb_path = " → ".join([s.replace("-", " ").title() for s in segments])
    context = {
        "title": title,
        "full_path": f"/{path}",
        "breadcrumb_path": breadcrumb_path,
        "description": f"Путь: {breadcrumb_path}",
    }
    return render(request, "tree_menu/page.html", context)
