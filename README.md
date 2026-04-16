# 香烟管理系统

基于 Django 4.2 LTS 的香烟管理系统，包含用户认证、香烟信息CRUD功能，支持 Railway 一键部署。

## 功能特性

- ✅ 用户登录/注销，未登录拦截
- ✅ 香烟信息管理（增删改查）
- ✅ 香烟字段：名称、品牌、进价、售价、库存、规格、备注
- ✅ 数据列表展示，分页搜索
- ✅ 简洁后台管理界面，响应式设计
- ✅ 生产环境就绪，支持 Railway 部署

## 技术栈

- **后端**: Python 3.11 + Django 4.2 LTS
- **数据库**: MySQL (生产环境) / SQLite (开发环境)
- **前端**: 原生 HTML/CSS/JavaScript
- **认证**: Django 原生认证系统
- **部署**: Railway, Gunicorn, Whitenoise
- **配置**: 环境变量管理，无硬编码

## 项目结构

```
├── manage.py
├── requirements.txt
├── Procfile                 # Railway 进程配置
├── runtime.txt              # Python 版本
├── .env.example             # 环境变量模板
├── static/                  # 静态文件
│   ├── css/style.css
│   └── js/main.js
├── templates/               # HTML 模板
│   ├── base.html
│   ├── login.html
│   ├── index.html
│   ├── cigarette_list.html
│   ├── cigarette_form.html
│   └── partials/
├── farm/                    # 主项目配置
│   ├── settings.py         # 环境变量配置
│   ├── urls.py
│   └── wsgi.py
└── cigs/                    # 香烟业务应用
    ├── models.py           # 数据模型
    ├── views.py            # 视图函数
    ├── forms.py            # 表单验证
    └── urls.py             # 应用路由
```

## 快速开始

### 1. 本地开发环境

#### 1.1 克隆项目
```bash
git clone <repository-url>
cd cigarette-management
```

#### 1.2 创建虚拟环境
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

#### 1.3 安装依赖
```bash
pip install -r requirements.txt
```

#### 1.4 配置环境变量
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，配置以下变量：
# DJANGO_SECRET_KEY=your-secret-key
# DJANGO_DEBUG=True
# USE_SQLITE=True  # 开发环境使用 SQLite
```

#### 1.5 数据库迁移
```bash
# 应用数据库迁移
python manage.py migrate

# 创建超级用户（可选）
python manage.py createsuperuser
```

#### 1.6 启动开发服务器
```bash
python manage.py runserver
```

访问 http://localhost:8000 使用系统。

### 2. 生产环境部署 (Railway)

#### 2.1 准备部署
1. 将代码推送到 GitHub 仓库
2. 确保 `requirements.txt`, `Procfile`, `runtime.txt` 文件存在

#### 2.2 Railway 部署步骤
1. **访问 Railway** (https://railway.app)
2. **新建项目** → "Deploy from GitHub repo"
3. **连接 GitHub 仓库**，选择本项目
4. **配置环境变量** (在 Railway Dashboard 的 Variables 标签页)：
   ```
   DJANGO_SECRET_KEY=your-production-secret-key
   DJANGO_DEBUG=False
   DJANGO_ALLOWED_HOSTS=*.railway.app
   DB_NAME=railway
   DB_USER=railway
   DB_PASSWORD=从 Railway MySQL 插件获取
   DB_HOST=从 Railway MySQL 插件获取
   DB_PORT=从 Railway MySQL 插件获取
   USE_SQLITE=False
   ```
5. **添加 MySQL 插件**：在 Railway Dashboard 点击 "New" → "MySQL"
6. **自动部署**：Railway 会自动检测 Django 项目并部署

#### 2.3 部署后操作
```bash
# 通过 Railway CLI 或 Dashboard 终端运行命令
railway run python manage.py migrate
railway run python manage.py collectstatic --noinput
railway run python manage.py createsuperuser
```

#### 2.4 访问应用
部署完成后，Railway 会提供一个 `*.railway.app` 域名，点击即可访问。

## 环境变量说明

| 变量名 | 说明 | 示例值 |
|--------|------|--------|
| `DJANGO_SECRET_KEY` | Django 安全密钥 | `django-insecure-...` |
| `DJANGO_DEBUG` | 调试模式 | `False` (生产) / `True` (开发) |
| `DJANGO_ALLOWED_HOSTS` | 允许的主机 | `localhost,127.0.0.1,*.railway.app` |
| `DB_NAME` | 数据库名称 | `cigarette_db` |
| `DB_USER` | 数据库用户 | `root` |
| `DB_PASSWORD` | 数据库密码 | `your-password` |
| `DB_HOST` | 数据库主机 | `localhost` |
| `DB_PORT` | 数据库端口 | `3306` |
| `USE_SQLITE` | 使用 SQLite (开发) | `True` (开发) / `False` (生产) |

## 管理命令

```bash
# 创建数据迁移
python manage.py makemigrations cigs

# 应用迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 收集静态文件 (生产环境)
python manage.py collectstatic --noinput

# 启动 Gunicorn (生产环境)
gunicorn farm.wsgi --log-file -
```

## 开发说明

### 数据库配置
- 开发环境：默认使用 SQLite (配置 `USE_SQLITE=True`)
- 生产环境：使用 MySQL，通过环境变量配置连接

### 静态文件处理
- 开发环境：Django 内置静态文件服务
- 生产环境：使用 Whitenoise 中间件服务静态文件

### 安全配置
- 生产环境自动启用 HTTPS 重定向
- 安全 Cookie 设置
- HSTS 头部设置
- CSRF 保护

## 功能截图

1. **登录页面** - 简洁的登录表单
2. **后台主页** - 统计卡片和快速操作
3. **香烟列表** - 表格展示，分页搜索
4. **添加/编辑香烟** - 表单验证，售价不能低于进价

## 故障排除

### 常见问题

1. **MySQL 连接失败**
   - 检查 MySQL 服务是否运行
   - 确认环境变量配置正确
   - 验证数据库用户权限

2. **静态文件 404 错误**
   - 生产环境运行 `collectstatic`
   - 检查 Whitenoise 中间件配置
   - 确认 `STATIC_ROOT` 路径正确

3. **Railway 部署失败**
   - 检查 `requirements.txt` 依赖
   - 查看 Railway 部署日志
   - 验证环境变量配置

### 日志查看
```bash
# Railway 日志
railway logs

# 本地日志
python manage.py runserver
```

## 许可证

本项目仅供学习参考，请遵守相关法律法规。

## 联系方式

如有问题，请提交 Issue 或联系维护者。

---

**注意事项**：
- 生产环境务必设置强密码和复杂密钥
- 定期备份数据库
- 监控系统日志和安全事件