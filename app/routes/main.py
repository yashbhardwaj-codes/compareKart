from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models import User, Product, Store, ProductPrice
from sqlalchemy import func
from app.routes.auth import admin_required

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect(url_for('main.admin_dashboard'))
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    # Calculate stats
    total_products = Product.query.count()
    
    # Calculate number of unique categories
    total_categories = db.session.query(func.count(Product.category.distinct())).scalar() or 0
    
    # Calculate number of stores
    total_stores = Store.query.count()
    
    # Fetch recent products (limit 5)
    recent_products = Product.query.order_by(Product.created_at.desc()).limit(5).all()
    
    # Pre-calculate prices range for display
    recent_products_data = []
    for product in recent_products:
        prices = [p.price for p in product.prices]
        min_price = min(prices) if prices else None
        max_price = max(prices) if prices else None
        num_stores = len(prices)
        recent_products_data.append({
            'product': product,
            'min_price': min_price,
            'max_price': max_price,
            'num_stores': num_stores
        })

    return render_template(
        'main/dashboard.html',
        total_products=total_products,
        total_categories=total_categories,
        total_stores=total_stores,
        recent_products=recent_products_data
    )

@main_bp.route('/admin/dashboard')
@login_required
@admin_required
def admin_dashboard():
    total_users = User.query.count()
    total_products = Product.query.count()
    total_categories = db.session.query(func.count(Product.category.distinct())).scalar() or 0
    total_stores = Store.query.count()
    
    return render_template(
        'main/admin_dashboard.html',
        total_users=total_users,
        total_products=total_products,
        total_categories=total_categories,
        total_stores=total_stores
    )
