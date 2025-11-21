from django.db import models
from django.urls import reverse, NoReverseMatch
from django.core.exceptions import ValidationError


class Menu(models.Model):
    """Меню - контейнер для пунктов меню"""

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название меню",
        help_text="Уникальное название меню для использования в шаблоне",
    )
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Меню"
        verbose_name_plural = "Меню"
        ordering = ["name"]

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    """Пункт меню с поддержкой вложенности"""

    menu = models.ForeignKey(
        Menu, on_delete=models.CASCADE, related_name="items", verbose_name="Меню"
    )
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="children",
        verbose_name="Родительский пункт",
    )
    title = models.CharField(max_length=100, verbose_name="Название")
    url = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="URL",
        help_text="Прямой и полный URL (например: /contacts/offices/test/) или оставьте пустым, если используете named URL",
    )
    named_url = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Named URL",
        help_text="Название URL из urls.py (например: tree_menu:home)",
    )
    order = models.IntegerField(default=0, verbose_name="Порядок сортировки")

    class Meta:
        verbose_name = "Пункт меню"
        verbose_name_plural = "Пункты меню"
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def clean(self):
        """Валидация модели"""
        super().clean()
        
        # Проверка: должен быть указан либо URL, либо Named URL
        if not self.url and not self.named_url:
            raise ValidationError(
                "Необходимо указать либо URL, либо Named URL"
            )
        
        # Проверка: не должны быть указаны оба поля одновременно
        if self.url and self.named_url:
            raise ValidationError(
                "Укажите только одно: либо URL, либо Named URL (не оба)"
            )
        
        # Проверка: Named URL должен существовать
        if self.named_url:
            try:
                reverse(self.named_url)
            except NoReverseMatch:
                raise ValidationError({
                    'named_url': f'Named URL "{self.named_url}" не существует. '
                                f'Проверьте urls.py. '
                                f'Правильный формат: "tree_menu:home" или "admin:index"'
                })

    def get_url(self):
        """Получить URL пункта меню"""
        if self.named_url:
            try:
                return reverse(self.named_url)
            except NoReverseMatch:
                return "#"
        return self.url or "#"
