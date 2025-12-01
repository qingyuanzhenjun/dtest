from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Host
from .forms import HostForm
import json
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login

# Create your views here.
@login_required
def index(request):
    hosts = Host.objects.all()
    return render(request,"main.html",{"hosts_list":hosts})



@login_required
def add(request):
    if request.method == "POST":
        form = HostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm()
    return render(request, 'add.html', {'form': form})


@login_required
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


@login_required
def delete(request, pk):
    host = get_object_or_404(Host, pk=pk)
    if request.method == "POST":
        host.delete()
        return redirect('index')
    # 对于 GET 请求，直接返回首页，避免跳转到单独确认页面
    return redirect('index')

@csrf_exempt
def collect(request):
    """
    资产采集接口
    :param request:
    字典格式为：
    {
        "hostname": "host1",
        "ip": "192.168.1.1",
        "cpu": "Intel(R) Xeon(R) CPU E5-2630 v4 @ 2.20GHz",
        "mem": "32GB",
        "disk": "1TB",
        "desc": "测试主机"
    }
    :reyurn:
    """
    if request.method == 'POST':
        asset_info = json.loads(request.body)
        print("客户端上传字典：", asset_info)
        hostname = asset_info.get('hostname')
        ip = asset_info.get('ip')
        cpu = asset_info.get('cpu')
        mem = asset_info.get('mem')
        disk = asset_info.get('disk')
        desc = asset_info.get('desc')
        try:
            host = Host.objects.get(hostname=hostname)
        except Host.DoesNotExist:
            host = Host()
        host.hostname = hostname
        host.ip = ip
        host.cpu = cpu
        host.mem = mem
        host.disk = disk
        host.desc = desc
        host.save()
    return HttpResponse("success")


def register(request):
    """注册新用户并自动登录"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

