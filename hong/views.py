from django.shortcuts import render,HttpResponse
from .models import Host
# Create your views here.
def index(request):
    hosts = Host.objects.all()
    return render(request,"main.html",{"host_list":hosts})


def add(request):
    return render(request,"add.html")

