import os
import sys

# 设置Django设置模块环境变量
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

# 初始化Django
import django
django.setup()

# 设置超级用户密码
from django.contrib.auth import get_user_model
User = get_user_model()
user = User.objects.get(username='admin')
user.set_password('admin123')
user.save()

print('超级用户密码已设置为: admin123')