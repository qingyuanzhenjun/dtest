from django.contrib import admin
from django.urls import path,include
from hong import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hong.urls')),
]
