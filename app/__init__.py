from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    @login_manager.unauthorized_handler
    def unauthorized():
        from flask import request, redirect, url_for, flash
        if request.path.startswith('/admin') or request.path.startswith('/products/add') or 'edit' in request.path or 'delete' in request.path:
            flash('Please log in as an administrator to access this page.', 'warning')
            return redirect(url_for('auth.admin_login', next=request.path))
        flash('Please log in to access this page.', 'info')
        return redirect(url_for('auth.login', next=request.path))

    # Register Blueprints
    from app.routes.auth import auth_bp
    from app.routes.main import main_bp
    from app.routes.products import products_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(products_bp)

    @app.errorhandler(403)
    def forbidden_error(error):
        from flask import render_template
        return render_template('errors/403.html'), 403

    @app.context_processor
    def inject_now():
        from datetime import datetime
        return {'datetime_now': datetime.utcnow()}

    # Shell context for flask cli
    @app.shell_context_processor
    def make_shell_context():
        from app.models import User, Product, Store, ProductPrice
        return {'db': db, 'User': User, 'Product': Product, 'Store': Store, 'ProductPrice': ProductPrice}

    return app
