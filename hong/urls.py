from django.urls import path
from . import views 

urlpatterns = [
    path('', views.index, name='index'),
    path('hong/', views.hong, name='hong'), 
    path('hong/asset/<int:asset_id>/', views.asset, name='asset'),
]
