from django import template
from django.utils.safestring import mark_safe
from django.db.models import Prefetch
from ..models import Menu, MenuItem

register = template.Library()


@register.simple_tag(takes_context=True)
def draw_menu(context, menu_name):
    request = context.get("request")
    if not request:
        return ""
    current_url = request.path
    try:
        menu = Menu.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=MenuItem.objects.select_related("parent").order_by(
                    "order", "title"
                ),
            )
        ).get(name=menu_name)
        menu_items = list(menu.items.all())
    except Menu.DoesNotExist:
        return ""
    if not menu_items:
        return ""
    items_dict = {item.id: item for item in menu_items}
    active_item = None
    for item in menu_items:
        if item.get_url() == current_url:
            active_item = item
            break
    expanded_ids = set()
    if active_item:
        current = active_item
        while current:
            expanded_ids.add(current.id)
            if current.parent_id:
                expanded_ids.add(current.parent_id)
                current = items_dict.get(current.parent_id)
            else:
                current = None
        for item in menu_items:
            if item.parent_id == active_item.id:
                expanded_ids.add(item.id)
    root_items = [item for item in menu_items if item.parent_id is None]
    children_dict = {}
    for item in menu_items:
        if item.parent_id:
            if item.parent_id not in children_dict:
                children_dict[item.parent_id] = []
            children_dict[item.parent_id].append(item)

    def build_menu_html(items, level=0):
        if not items:
            return ""
        html = f'<ul class="menu-level-{level}">\n'
        for item in items:
            item_classes = []
            if active_item and item.id == active_item.id:
                item_classes.append("active")
            if item.id in expanded_ids or level == 0:
                item_classes.append("expanded")
            has_children = item.id in children_dict
            if has_children:
                item_classes.append("has-children")
            class_attr = f' class="{" ".join(item_classes)}"' if item_classes else ""
            html += f"  <li{class_attr}>\n"
            html += f'    <a href="{item.get_url()}">{item.title}</a>\n'
            if has_children and (item.id in expanded_ids or level == 0):
                html += build_menu_html(children_dict[item.id], level + 1)
            html += "  </li>\n"
        html += "</ul>\n"
        return html

    menu_html = build_menu_html(root_items)
    return mark_safe(menu_html)
