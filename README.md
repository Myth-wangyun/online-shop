# 🛍️ 极简商店 - 可商用电商演示

> 基于 Flask + Stripe 的真实支付电商网站，适合作品集展示或小规模商用。

## ✨ 功能特性

- 商品展示（支持分类、图片）
- 购物车（Session 存储，无需登录）
- 真实支付集成（Stripe 测试模式，可用信用卡模拟）
- 订单自动记录
- 响应式界面（Bootstrap 5）
- 轻量级 SQLite 数据库，可平滑迁移到 PostgreSQL

## 🧱 技术栈

| 类别       | 技术                              |
| ---------- | --------------------------------- |
| 后端       | Python Flask                      |
| 数据库     | SQLite + Flask-SQLAlchemy         |
| 支付       | Stripe Checkout（测试/正式）      |
| 前端       | Bootstrap 5 + Font Awesome + 原生 JS |
| 部署       | Railway / Render / 任意云服务器   |

## 📦 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/你的用户名/online-shop.git
cd online-shop
2. 创建虚拟环境（推荐）
bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
3. 安装依赖
bash
pip install -r requirements.txt
4. 配置环境变量
在项目根目录创建 .env 文件，填入你的 Stripe 测试密钥（免费注册）：

text
STRIPE_PUBLISHABLE_KEY=pk_test_xxxxxxxx
STRIPE_SECRET_KEY=sk_test_xxxxxxxx
5. 初始化数据库
首次运行会自动创建数据库和示例商品（无需手动操作）。

6. 运行应用
bash
python app.py
访问 http://127.0.0.1:5000 即可体验。

7. 测试支付
在 Stripe 测试模式下，使用以下信用卡号：

卡号：4242 4242 4242 4242

有效期：任意未来日期

CVC：任意三位数

🚀 部署到公网（推荐 Railway）
将代码推送到 GitHub 仓库。

注册 Railway 并登录。

点击 New Project → Deploy from GitHub repo。

选择你的仓库，添加环境变量（同上）。

部署成功后，你会获得 https://xxx.up.railway.app 地址。

📁 项目结构
text
online-shop/
├── app.py              # 主程序
├── requirements.txt    # 依赖列表
├── .env                # 环境变量（不提交）
├── templates/          # HTML 模板
│   ├── index.html
│   ├── cart.html
│   └── success.html
└── instance/           # 数据库文件（自动生成）
    └── shop.db
🔧 后续改进方向（商用增强）
用户注册/登录（Flask-Login）

商品管理后台（Flask-Admin）

库存管理（扣减、预警）

订单邮件通知（Flask-Mail）

支持支付宝/微信支付（可对接 ascs 或 payjs）

Docker 容器化部署

📝 注意事项
.env 文件包含敏感密钥，请勿提交到 GitHub（已在 .gitignore 中）。

生产环境请将 app.secret_key 改为固定复杂字符串。

若需使用真实支付，将 Stripe 密钥切换为 live 模式。

📄 许可证
MIT License

🙏 致谢
本项目为教学演示而构建，感谢 Stripe 提供的测试环境。

text

---

## 📁 补充缺失的文件

虽然你不需要运行，但为了让 README 真实有效，建议你补上 `requirements.txt` 和 `.gitignore`：

### `requirements.txt`
```txt
Flask==2.3.3
Flask-SQLAlchemy==3.1.1
stripe==7.12.0
python-dotenv==1.0.0
.gitignore
gitignore
venv/
__pycache__/
instance/
.env
*.pyc
.DS_Store
💡 关于 CSS/JS 和 shop.db 的说明
CSS/JS：代码中已内嵌在 HTML 里，无需额外文件。如果你希望拆分，可以在 static/ 文件夹下创建 style.css 和 script.js，然后在模板中引用。我可以帮你改写，但目前的版本足够清晰。

shop.db：它会在第一次运行 python app.py 时自动生成，不需要提前创建。这也是为什么 README 中强调“首次运行自动创建”。

现在你可以把 README.md、requirements.txt、.gitignore 以及之前创建的 app.py 和 templates/ 文件夹一起上传到 GitHub。你的个人主页上就可以展示这个项目了。如果有任何需要调整的地方，随时告诉我。