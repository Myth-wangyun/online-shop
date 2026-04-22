import os
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import stripe
from dotenv import load_dotenv

load_dotenv()  # 加载 .env 文件

app = Flask(__name__)
app.secret_key = os.urandom(24)  # 用于 session 加密

# 数据库配置
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shop.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Stripe 配置
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
PUBLISHABLE_KEY = os.getenv('STRIPE_PUBLISHABLE_KEY')

# ------------------------- 数据模型 -------------------------
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)      # 单位：元
    category = db.Column(db.String(50))
    image_url = db.Column(db.String(200))
    description = db.Column(db.Text)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    items = db.Column(db.Text)        # 存储 JSON 字符串
    total = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')
    stripe_payment_intent = db.Column(db.String(100))

# 创建数据库表（只需运行一次）
with app.app_context():
    db.create_all()
    # 如果数据库为空，添加示例商品
    if Product.query.count() == 0:
        sample_products = [
            Product(name="无线蓝牙耳机", price=299, category="electronics", image_url="https://picsum.photos/id/1/200/200", description="高音质，续航20小时"),
            Product(name="4K运动相机", price=899, category="electronics", image_url="https://picsum.photos/id/20/200/200"),
            Product(name="纯棉T恤", price=79, category="clothing", image_url="https://picsum.photos/id/26/200/200"),
            Product(name="Python编程从入门到实践", price=68, category="books", image_url="https://picsum.photos/id/0/200/200")
        ]
        db.session.add_all(sample_products)
        db.session.commit()

# ------------------------- API 路由 -------------------------
@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products, stripe_pk=PUBLISHABLE_KEY)

@app.route('/api/cart', methods=['GET', 'POST', 'DELETE'])
def cart_api():
    """购物车接口：存储于 session 中（适合未登录用户）"""
    if 'cart' not in session:
        session['cart'] = {}
    cart = session['cart']
    if request.method == 'POST':
        data = request.get_json()
        product_id = str(data['product_id'])
        quantity = data.get('quantity', 1)
        cart[product_id] = cart.get(product_id, 0) + quantity
        session['cart'] = cart
        return jsonify({'status': 'ok', 'cart': cart})
    elif request.method == 'DELETE':
        product_id = str(request.get_json()['product_id'])
        if product_id in cart:
            del cart[product_id]
            session['cart'] = cart
        return jsonify({'status': 'ok'})
    else:  # GET
        # 获取商品详情
        product_ids = [int(pid) for pid in cart.keys()]
        products = Product.query.filter(Product.id.in_(product_ids)).all()
        items = []
        for p in products:
            items.append({
                'id': p.id,
                'name': p.name,
                'price': p.price,
                'quantity': cart[str(p.id)],
                'image_url': p.image_url
            })
        total = sum(item['price'] * item['quantity'] for item in items)
        return jsonify({'items': items, 'total': total})

@app.route('/cart')
def cart_page():
    return render_template('cart.html', stripe_pk=PUBLISHABLE_KEY)

@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    """创建 Stripe Checkout 会话"""
    cart = session.get('cart', {})
    if not cart:
        return jsonify({'error': 'Cart is empty'}), 400

    # 获取购物车商品详情
    product_ids = [int(pid) for pid in cart.keys()]
    products = Product.query.filter(Product.id.in_(product_ids)).all()
    line_items = []
    for p in products:
        line_items.append({
            'price_data': {
                'currency': 'cny',
                'unit_amount': int(p.price * 100),  # Stripe 用分
                'product_data': {'name': p.name},
            },
            'quantity': cart[str(p.id)],
        })
    try:
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=line_items,
            mode='payment',
            success_url=url_for('payment_success', _external=True) + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=url_for('cart_page', _external=True),
        )
        return jsonify({'sessionId': checkout_session.id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/payment-success')
def payment_success():
    session_id = request.args.get('session_id')
    # 可选：验证 Stripe session，保存订单到数据库
    # 清空购物车
    session.pop('cart', None)
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)