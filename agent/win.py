#! /usr/bin/env python
# -*- coding: utf-8 -*-
import socket
import os
import platform
import json
import requests
import psutil

# 基本信息：主机名
def get_hostname():
    return platform.node()

# 基本信息：IP（带简化回退）
def get_ip():
    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)
    except Exception:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ipaddr = s.getsockname()[0]
            s.close()
            return ipaddr
        except Exception:
            return "127.0.0.1"

# CPU 详细信息（核心数 + 使用率）
def get_cpu_info():
    try:
        physical = psutil.cpu_count(logical=False) or 0
        logical = psutil.cpu_count(logical=True) or 0
        usage = psutil.cpu_percent(interval=0.5)
        return {
            'physical_cores': physical,
            'logical_cores': logical,
            'usage_percent': usage
        }
    except Exception:
        return {
            'physical_cores': None,
            'logical_cores': None,
            'usage_percent': None
        }

# 内存详细信息（容量 + 使用率）
def get_mem_info():
    try:
        memory = psutil.virtual_memory()
        return {
            'total_gb': round(memory.total / (1024**3), 2),
            'available_gb': round(memory.available / (1024**3), 2),
            'used_gb': round(memory.used / (1024**3), 2),
            'usage_percent': memory.percent
        }
    except Exception:
        return {
            'total_gb': None,
            'available_gb': None,
            'used_gb': None,
            'usage_percent': None
        }

# 自动提取系统盘符（不硬编码）
def get_system_drive():
    # 优先使用环境变量
    drive = os.environ.get('SystemDrive')
    if drive:
        return drive
    system_root = os.environ.get('SystemRoot')
    if system_root:
        d = os.path.splitdrive(system_root)[0]
        if d:
            return d
    # 尝试从分区枚举获取
    try:
        for p in psutil.disk_partitions(all=False):
            d = os.path.splitdrive(p.mountpoint)[0]
            if d:
                return d
    except Exception:
        pass
    # 回退到当前工作目录盘符
    d = os.path.splitdrive(os.getcwd())[0]
    if d:
        return d
    # 最后兜底（极少走到这一步）
    return 'C:'

# 系统盘详细信息（容量 + 使用率）
def get_disk_info():
    drive = get_system_drive()
    root = drive + '\\'
    try:
        usage = psutil.disk_usage(root)
        return {
            'drive': drive,
            'total_gb': round(usage.total / (1024**3), 2),
            'used_gb': round(usage.used / (1024**3), 2),
            'free_gb': round(usage.free / (1024**3), 2),
            'usage_percent': round((usage.used / usage.total) * 100, 2)
        }
    except Exception:
        return {
            'drive': drive
        }

# 返回详细信息（CPU/内存/系统盘）
def all_data():
    asset_info = {
        'hostname': get_hostname(),
        'ip': get_ip(),
        'cpu': get_cpu_info(),
        'mem': get_mem_info(),
        'disk': get_disk_info(),
        'desc': f"Windows Agent - {platform.system()} {platform.release()}"
    }
    return json.dumps(asset_info, ensure_ascii=False)

def post_data(url, data):
    try:
        headers = {'Content-Type': 'application/json'}
        r = requests.post(url, data=data, headers=headers, timeout=30)
        print(f"状态码: {r.status_code}")
        if r.status_code == 200:
            print("数据发送成功!")
        else:
            print(f"发送失败: {r.text}")
        return r.status_code
    except requests.exceptions.RequestException as e:
        print(f"网络错误: {e}")
        return None

if __name__ == "__main__":
    print("Windows 系统监控Agent启动...")
    data = all_data()
    print(f"数据内容: {data}")
    result = post_data("http://localhost:8000/collect/", data)
    if result == 200:
        print("监控数据上报成功!")
    else:
        print("监控数据上报失败!")