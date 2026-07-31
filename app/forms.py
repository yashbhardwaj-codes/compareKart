from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, TextAreaField, DecimalField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError
from app.models import User, Store

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email Address', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, max=120)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match.')])
    submit = SubmitField('Sign Up')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username is already taken. Please choose a different one.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email address is already registered.')

class LoginForm(FlaskForm):
    username_or_email = StringField('Username or Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class ProductForm(FlaskForm):
    name = StringField('Product Name', validators=[DataRequired(), Length(max=200)])
    category = StringField('Category', validators=[DataRequired(), Length(max=100)])
    image_url = StringField('Image URL', validators=[Optional(), Length(max=500)])
    description = TextAreaField('Description', validators=[Optional()])
    submit = SubmitField('Save Product')

    def __init__(self, *args, **kwargs):
        super(ProductForm, self).__init__(*args, **kwargs)
        # Dynamically append store price fields
        try:
            stores = Store.query.all()
            for store in stores:
                field_name = f'price_{store.id}'
                field_label = f'Price at {store.name} ($)'
                url_field_name = f'url_{store.id}'
                url_field_label = f'{store.name} Link'

                # Decimal field for price
                price_field = DecimalField(field_label, validators=[Optional()], places=2)
                price_bound = price_field.bind(form=self, name=field_name, prefix=self._prefix)
                self._fields[field_name] = price_bound

                # String field for product link/URL
                url_field = StringField(url_field_label, validators=[Optional(), Length(max=500)])
                url_bound = url_field.bind(form=self, name=url_field_name, prefix=self._prefix)
                self._fields[url_field_name] = url_bound

            # Re-run processing for dynamic fields
            from flask import request
            formdata = None
            if request and request.method in ('POST', 'PUT', 'PATCH'):
                formdata = request.form

            obj = kwargs.get('obj')
            for store in stores:
                p_name = f'price_{store.id}'
                u_name = f'url_{store.id}'

                # Process Price
                if obj is not None and hasattr(obj, p_name):
                    self._fields[p_name].process(formdata, getattr(obj, p_name))
                else:
                    self._fields[p_name].process(formdata)

                # Process URL
                if obj is not None and hasattr(obj, u_name):
                    self._fields[u_name].process(formdata, getattr(obj, u_name))
                else:
                    self._fields[u_name].process(formdata)
        except Exception:
            # Handle cases where db table doesn't exist yet (e.g. initial migrations or seed setups)
            pass
