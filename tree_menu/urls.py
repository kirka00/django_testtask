from django.urls import path, re_path
from . import views

app_name = "tree_menu"

urlpatterns = [
    path("", views.home, name="home"),
    re_path(r"^(?P<path>.+)/$", views.page, name="page"),
]
