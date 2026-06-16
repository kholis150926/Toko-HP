from django.urls import path
from . import views   # import views dari folder ini (titik = folder saat ini)

urlpatterns = [
    path('', views.index, name='index'),  # '' = root URL → panggil fungsi index
]