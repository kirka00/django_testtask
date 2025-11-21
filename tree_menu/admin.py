from django.contrib import admin
from .models import Menu, MenuItem


class MenuItemInline(admin.TabularInline):
    """Inline для редактирования пунктов меню"""

    model = MenuItem
    extra = 1
    fields = ("title", "parent", "url", "named_url", "order")


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    """Админка для меню"""

    list_display = ("name", "description")
    search_fields = ("name", "description")
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    """Админка для пунктов меню"""

    list_display = ("title", "menu", "parent", "url", "named_url", "order")
    list_filter = ("menu",)
    search_fields = ("title", "url", "named_url")
    list_editable = ("order",)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("menu", "parent")
