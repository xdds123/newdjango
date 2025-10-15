from django.contrib.auth import get_user_model

# 获取用户模型
User = get_user_model()

# 获取admin用户并设置密码
user = User.objects.get(username='admin')
user.set_password('admin123')
user.save()

print('超级用户密码已设置为: admin123')