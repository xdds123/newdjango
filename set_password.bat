@echo off
cd /d "%~dp0"
python -c "import os; import sys; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings'); import django; django.setup(); from django.contrib.auth import get_user_model; User = get_user_model(); user = User.objects.get(username='admin'); user.set_password('admin123'); user.save(); print('超级用户密码已设置为: admin123')"
pause