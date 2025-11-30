from django.shortcuts import render, redirect, get_object_or_404
from .models import Host
from .forms import HostForm
# Create your views here.
def index(request):
    hosts = Host.objects.all()
    return render(request,"main.html",{"hosts_list":hosts})



def add(request):
    if request.method == "POST":
        form = HostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm()
    return render(request, 'add.html', {'form': form})


def edit(request, pk):
    host = get_object_or_404(Host, pk=pk)
    if request.method == "POST":
        form = HostForm(request.POST, instance=host)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm(instance=host)
    return render(request, 'edit.html', {'form': form, 'host': host})


def delete(request, pk):
    host = get_object_or_404(Host, pk=pk)
    if request.method == "POST":
        host.delete()
        return redirect('index')
    # 对于 GET 请求，直接返回首页，避免跳转到单独确认页面
    return redirect('index')