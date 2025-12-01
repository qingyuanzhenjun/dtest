# 项目使用说明

## 开发启动（uvicorn）

- 安装依赖：
  - `pip install uvicorn`
- 启动（自动重载、开发用）：
  - `python -m uvicorn mysite.asgi:application --host 127.0.0.1 --port 8000 --reload`
  - 或：`uvicorn mysite.asgi:application --host 127.0.0.1 --port 8000 --reload`

## 另一种开发方式（Django 自带）

- `python manage.py runserver 127.0.0.1:8000`

## 生产部署提示

- 在 `mysite/settings.py` 设置：
  - `DEBUG = False`
  - `ALLOWED_HOSTS = ['你的域名或IP']`
- 收集静态文件：`python manage.py collectstatic`
- 生产环境建议使用前端服务器（如 Nginx/IIS）或中间件（如 `whitenoise`）来提供静态资源。
- 生产运行示例（关闭自动重载）：
  - `python -m uvicorn mysite.asgi:application --host 0.0.0.0 --port 8000`