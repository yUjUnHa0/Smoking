# 香烟管理系统 - 本地部署文档

本文档提供详细的本地开发和部署指南，适用于 Windows 环境。

## 📋 系统要求

- **操作系统**: Windows 10/11
- **Python 版本**: 3.11 或更高版本 (推荐 3.11.x)
- **内存**: 至少 2GB RAM
- **磁盘空间**: 至少 200MB 可用空间

## 🚀 快速开始

### 步骤 1: 获取项目代码

```bash
# 如果从 GitHub 克隆
git clone <repository-url>
cd cigarette-management

# 如果已有项目文件
cd d:\Desktop\Smoke
```

### 步骤 2: 创建并激活虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows PowerShell
venv\Scripts\Activate.ps1

# Windows 命令提示符 (CMD)
venv\Scripts\activate.bat

# 验证激活成功 (应该显示虚拟环境路径)
where python
```

### 步骤 3: 安装依赖包

```bash
# 升级 pip
python -m pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt

# 验证安装
pip list
```

### 步骤 4: 配置环境变量

```bash
# 复制环境变量模板
copy .env.example .env

# 编辑 .env 文件，使用文本编辑器打开，修改以下配置：
# 推荐使用 Notepad++ 或 VS Code 编辑
```

#### .env 文件配置示例:

```env
# Django设置
DJANGO_SECRET_KEY=django-insecure-your-unique-secret-key-here
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

# 数据库设置 (开发环境使用 SQLite)
USE_SQLITE=True

# MySQL设置 (生产环境使用，本地开发可忽略)
DB_NAME=cigarette_db
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
```

**注意**: 对于开发环境，强烈建议设置 `USE_SQLITE=True` 使用 SQLite 数据库。

### 步骤 5: 数据库初始化

```bash
# 应用数据库迁移
python manage.py migrate

# 输出示例:
# Operations to perform:
#   Apply all migrations: admin, auth, contenttypes, sessions, cigs
# Running migrations:
#   Applying XXXX... OK
```

### 步骤 6: 创建超级用户

```bash
# 创建管理员账户
python manage.py createsuperuser

# 按照提示输入信息:
# 用户名 (leave blank to use 'computer-name'): admin
# 邮箱地址: admin@example.com
# 密码: ******
# 密码 (再次输入): ******
# Superuser created successfully.
```

### 步骤 7: 启动开发服务器

```bash
# 启动 Django 开发服务器
python manage.py runserver

# 输出示例:
# Watching for file changes with StatReloader
# Performing system checks...
# System check identified no issues (0 silenced).
# April 16, 2026 - 00:00:00
# Django version 4.2.30, using settings 'farm.settings'
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CTRL-BREAK.
```

### 步骤 8: 访问系统

1. 打开浏览器，访问: http://localhost:8000/
2. 系统会自动重定向到登录页面: http://localhost:8000/login/
3. 使用创建的超级用户凭证登录
   - 用户名: `admin` (或你设置的用户名)
   - 密码: 你设置的密码

## 🎯 功能测试

登录成功后，测试以下功能确保系统正常运行:

### 1. 后台主页
- 访问 http://localhost:8000/
- 查看欢迎信息和统计卡片
- 确认导航栏显示正确的用户信息

### 2. 香烟管理
- 点击导航栏 "香烟管理" 或主页的 "管理香烟" 按钮
- 查看香烟列表页面
- 测试搜索功能 (输入香烟名称或品牌)
- 测试分页功能 (如果有足够数据)

### 3. 添加香烟
- 点击 "添加香烟" 按钮
- 填写表单:
  - 香烟名称: 测试香烟
  - 品牌: 测试品牌
  - 进价: 10.00
  - 售价: 12.00 (必须大于进价)
  - 库存: 100
  - 规格: 选择 "20支/包"
- 点击 "保存"
- 确认添加成功，页面跳转回列表页

### 4. 编辑香烟
- 在香烟列表中找到刚添加的记录
- 点击 "编辑" 按钮
- 修改部分信息 (如库存改为 50)
- 点击 "保存"
- 确认修改成功

### 5. 删除香烟
- 在香烟列表中找到测试记录
- 点击 "删除" 按钮
- 在弹出的确认框点击 "确认删除"
- 确认记录已从列表中消失

### 6. 退出登录
- 点击导航栏右上角的 "退出" 按钮
- 确认被重定向到登录页面
- 尝试访问需要登录的页面，确认被重定向到登录页

## 🔧 高级配置

### 使用 MySQL 数据库 (可选)

如果你希望在本地使用 MySQL 数据库:

1. **安装 MySQL**
   - 下载 MySQL Installer: https://dev.mysql.com/downloads/installer/
   - 运行安装程序，选择 "Developer Default"
   - 设置 root 密码 (记住这个密码)
   - 完成安装

2. **创建数据库**
   ```sql
   -- 使用 MySQL 命令行或工具 (如 MySQL Workbench)
   CREATE DATABASE cigarette_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

3. **修改 .env 文件**
   ```env
   USE_SQLITE=False
   DB_NAME=cigarette_db
   DB_USER=root
   DB_PASSWORD=你的MySQL密码
   DB_HOST=localhost
   DB_PORT=3306
   ```

4. **重新运行迁移**
   ```bash
   python manage.py migrate
   ```

### 配置静态文件

开发环境 Django 会自动处理静态文件。生产环境需要:

```bash
# 收集静态文件
python manage.py collectstatic

# 输出示例:
# 131 static files copied to 'd:\Desktop\Smoke\staticfiles'.
```

### 使用 Gunicorn (生产环境测试)

```bash
# 安装 gunicorn (如果未安装)
pip install gunicorn

# 启动 Gunicorn 服务器
gunicorn farm.wsgi

# 访问 http://localhost:8000/ (默认端口 8000)
```

## ⚠️ 故障排除

### 常见问题 1: 虚拟环境激活失败

**问题**: `venv\Scripts\activate` 命令不工作

**解决方案**:
```bash
# 方法 1: 使用完整路径
.\venv\Scripts\activate

# 方法 2: 如果出现执行策略错误
# 以管理员身份打开 PowerShell，运行:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 方法 3: 直接使用虚拟环境中的 Python
venv\Scripts\python manage.py runserver
```

### 常见问题 2: 端口被占用

**问题**: `Address already in use`

**解决方案**:
```bash
# 使用不同的端口
python manage.py runserver 8001
python manage.py runserver 0.0.0.0:8000  # 监听所有网络接口

# 或者在启动前关闭占用端口的进程
netstat -ano | findstr :8000
taskkill /PID <进程ID> /F
```

### 常见问题 3: 数据库连接错误

**问题**: `django.db.utils.OperationalError`

**解决方案**:
```bash
# 1. 确保 .env 文件中 USE_SQLITE=True
# 2. 删除旧的数据库文件 (如果存在)
del db.sqlite3

# 3. 重新运行迁移
python manage.py migrate

# 4. 如果使用 MySQL，确保 MySQL 服务正在运行
# 打开服务管理器: services.msc
# 找到 "MySQL80" 或 "MySQL" 服务，确保状态为 "正在运行"
```

### 常见问题 4: 静态文件 404 错误

**问题**: CSS/JS 文件无法加载

**解决方案**:
```bash
# 1. 确保 settings.py 中的 STATIC 配置正确
# 2. 检查 static/ 目录是否存在且包含文件
# 3. 开发服务器自动服务静态文件，无需额外配置
# 4. 如果是生产环境测试，运行:
python manage.py collectstatic
```

### 常见问题 5: 模块导入错误

**问题**: `ModuleNotFoundError: No module named 'pymysql'`

**解决方案**:
```bash
# 确保在虚拟环境中重新安装依赖
venv\Scripts\pip install -r requirements.txt --force-reinstall
```

## 📊 数据库管理

### SQLite 数据库 (默认开发环境)

```bash
# 查看数据库内容 (需要安装 sqlite3 工具)
sqlite3 db.sqlite3

# SQLite 命令行操作
.tables
SELECT * FROM cigs_cigarette;
.exit
```

### 重置数据库

```bash
# 1. 删除数据库文件
del db.sqlite3

# 2. 重新运行迁移
python manage.py migrate

# 3. 重新创建超级用户
python manage.py createsuperuser
```

## 🛠️ 开发命令参考

### Django 管理命令

```bash
# 检查项目配置
python manage.py check

# 创建新的迁移文件
python manage.py makemigrations cigs

# 应用所有迁移
python manage.py migrate

# 查看迁移状态
python manage.py showmigrations

# 创建超级用户
python manage.py createsuperuser

# 启动开发服务器
python manage.py runserver
python manage.py runserver 8001  # 指定端口
python manage.py runserver 0.0.0.0:8000  # 允许网络访问

# 收集静态文件
python manage.py collectstatic

# 启动交互式 Django shell
python manage.py shell
```

### 虚拟环境管理

```bash
# 创建虚拟环境
python -m venv venv

# 激活 (Windows CMD)
venv\Scripts\activate.bat

# 激活 (Windows PowerShell)
venv\Scripts\Activate.ps1

# 停用虚拟环境
deactivate

# 导出依赖
pip freeze > requirements.txt

# 安装依赖
pip install -r requirements.txt
```

## 🔍 调试技巧

### 1. 查看详细错误信息

如果遇到错误，检查以下位置:

```bash
# 查看控制台输出
python manage.py runserver

# 查看 Django 错误页面
# 访问错误 URL，Django 会显示详细错误信息
```

### 2. 启用调试模式

确保 `.env` 文件中:
```env
DJANGO_DEBUG=True
```

### 3. 查看日志

在 `settings.py` 中添加日志配置:

```python
# 在 settings.py 末尾添加
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

### 4. 使用 Django Debug Toolbar (可选)

```bash
# 安装调试工具栏
pip install django-debug-toolbar

# 在 settings.py 中添加配置
INSTALLED_APPS += ['debug_toolbar']
MIDDLEWARE = ['debug_toolbar.middleware.DebugToolbarMiddleware'] + MIDDLEWARE

# 添加内部 IPs
INTERNAL_IPS = ['127.0.0.1']
```

## 📁 项目结构说明

```
d:\Desktop\Smoke\
├── .env                    # 本地环境变量 (不要提交到 Git)
├── .env.example           # 环境变量模板
├── .gitignore            # Git 忽略文件
├── README.md             # 项目总览文档
├── LOCAL_DEPLOYMENT.md   # 本文档
├── requirements.txt      # Python 依赖
├── Procfile             # Railway 部署配置
├── runtime.txt          # Python 版本
├── manage.py            # Django 管理脚本
├── db.sqlite3           # SQLite 数据库文件 (开发环境)
├── static/              # 静态文件
│   ├── css/
│   │   └── style.css   # 主样式表
│   └── js/
│       └── main.js     # 主 JavaScript
├── templates/           # HTML 模板
│   ├── base.html       # 基础模板
│   ├── login.html      # 登录页面
│   ├── index.html      # 后台主页
│   ├── cigarette_list.html    # 香烟列表
│   ├── cigarette_form.html    # 添加/编辑表单
│   ├── cigarette_confirm_delete.html  # 删除确认
│   └── partials/
│       └── messages.html      # 消息提示组件
├── farm/                # Django 项目配置
│   ├── __init__.py     # MySQL 适配器配置
│   ├── settings.py     # 项目设置
│   ├── urls.py         # URL 路由
│   └── wsgi.py         # WSGI 配置
└── cigs/               # 香烟业务应用
    ├── __init__.py
    ├── admin.py        # 管理员配置
    ├── apps.py
    ├── forms.py        # 表单验证
    ├── models.py       # 数据模型
    ├── views.py        # 视图函数
    ├── urls.py         # 应用路由
    └── migrations/     # 数据库迁移文件
```

## ✅ 验证清单

完成本地部署后，请检查以下项目:

- [ ] 虚拟环境成功创建并激活
- [ ] 所有依赖包安装完成 (`pip list`)
- [ ] `.env` 文件正确配置
- [ ] 数据库迁移成功 (`python manage.py migrate`)
- [ ] 超级用户创建成功
- [ ] 开发服务器正常启动 (`python manage.py runserver`)
- [ ] 能够访问登录页面 (http://localhost:8000/login/)
- [ ] 能够使用超级用户登录
- [ ] 后台主页正常显示
- [ ] 香烟管理功能正常工作 (增删改查)
- [ ] 搜索和分页功能正常
- [ ] 退出登录功能正常

## 📞 获取帮助

如果遇到问题无法解决:

1. **检查控制台错误信息**
2. **查看 Django 错误页面详情**
3. **验证环境变量配置**
4. **确认数据库连接设置**
5. **参考本文档的故障排除部分**

如需进一步帮助，请提供:
- 完整的错误信息
- 你的操作步骤
- 相关配置文件内容 (.env, settings.py 等)

---

**文档版本**: 1.0  
**最后更新**: 2026年4月16日  
**适用版本**: 香烟管理系统 v1.0  

祝您部署顺利！ 🎉