# Django项目说明

这是一个基础的Django项目，已经完成了以下设置：

## 项目信息
- Django版本：5.2.6
- 数据库：SQLite3
- 语言：中文
- 时区：Asia/Shanghai

## 已创建的超级用户
- 用户名：admin
- 邮箱：admin@example.com
- 密码：admin123

## 如何运行项目

1. 打开命令提示符或终端
2. 导航到项目目录：
   ```
   cd e:\项目2
   ```
3. 运行开发服务器：
   ```
   python manage.py runserver
   ```
4. 在浏览器中访问以下地址：
   - 项目首页：http://localhost:8000/
   - 管理后台：http://localhost:8000/admin/

## 项目结构
- manage.py：Django命令行工具
- myproject/：项目主目录
  - settings.py：项目配置文件
  - urls.py：URL路由配置
  - wsgi.py：WSGI配置，用于部署
  - asgi.py：ASGI配置，用于异步应用

## 注意事项
- 请在生产环境中修改SECRET_KEY
- 在生产环境中设置DEBUG=False
- 确保在生产环境中正确配置ALLOWED_HOSTS