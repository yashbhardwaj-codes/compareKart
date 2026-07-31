from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.String(500), nullable=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    prices = db.relationship('ProductPrice', back_populates='product', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Product {self.name}>'

class Store(db.Model):
    __tablename__ = 'stores'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    logo_url = db.Column(db.String(500), nullable=True)

    # Relationships
    prices = db.relationship('ProductPrice', back_populates='store', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Store {self.name}>'

class ProductPrice(db.Model):
    __tablename__ = 'product_prices'
    __table_args__ = (
        db.UniqueConstraint('product_id', 'store_id', name='_product_store_uc'),
    )

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    store_id = db.Column(db.Integer, db.ForeignKey('stores.id'), nullable=False)
    price = db.Column(db.Float, nullable=False)
    product_url = db.Column(db.String(500), nullable=True)

    # Relationships
    product = db.relationship('Product', back_populates='prices')
    store = db.relationship('Store', back_populates='prices')

    def __repr__(self):
        return f'<ProductPrice ProductID:{self.product_id} StoreID:{self.store_id} Price:{self.price}>'
