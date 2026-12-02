from django.urls import path, re_path

from . import views

app_name = 'news'

urlpatterns = [
    path('', views.home, name='home'),
    re_path(r'^news/(?P<slug>[-\w]+)/$', views.detail, name='detail'),
]
