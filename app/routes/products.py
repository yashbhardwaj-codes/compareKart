from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.models import Product, Store, ProductPrice
from app.forms import ProductForm
from app.routes.auth import admin_required

products_bp = Blueprint('products', __name__)

@products_bp.route('/products')
@login_required
def list_products():
    query = request.args.get('q', '').strip()
    category = request.args.get('category', '').strip()
    
    product_query = Product.query
    if query:
        product_query = product_query.filter(
            Product.name.ilike(f'%{query}%') | 
            Product.description.ilike(f'%{query}%')
        )
        # Filter out accessories (like cases, covers) unless requested in search query
        has_accessory_term = any(term in query.lower() for term in ["cover", "case", "glass", "charger", "guard", "protector"])
        if not has_accessory_term:
            for term in ["cover", "case", "glass", "charger", "guard", "protector"]:
                product_query = product_query.filter(~Product.name.ilike(f'%{term}%'))
    if category:
        product_query = product_query.filter_by(category=category)
        
    products = product_query.all()
    
    # Fetch distinct categories for sidebar filters
    distinct_categories = db.session.query(Product.category.distinct()).all()
    categories = sorted([c[0] for c in distinct_categories if c[0]])
    
    products_with_prices = []
    for p in products:
        prices = [pr.price for pr in p.prices]
        min_price = min(prices) if prices else None
        products_with_prices.append({
            'product': p,
            'min_price': min_price,
            'num_stores': len(prices)
        })

    # Real-time comparative scraping across global platforms (Amazon, Walmart, Flipkart, Myntra)
    external_results = []
    suggestion = None
    if query:
        from app.scraper import search_external_platforms
        external_results = search_external_platforms(query)
        
        # Filter available deals for comparative savings calculations
        available_deals = [r for r in external_results if r["price"] is not None]
        if available_deals:
            best_deal = available_deals[0]
            highest_deal = available_deals[-1]
            if highest_deal['price_usd'] > best_deal['price_usd'] and best_deal['price_usd'] > 0:
                price_diff_percent = ((highest_deal['price_usd'] - best_deal['price_usd']) / best_deal['price_usd']) * 100
                savings_text = f"save around {price_diff_percent:.0f}%"
            else:
                savings_text = "get the absolute best rate"
                
            suggestion = {
                "store": best_deal["store_name"],
                "price": f"{best_deal['currency']}{best_deal['price']}",
                "text": f"💡 Suggestion: Buy from **{best_deal['store_name']}** at **{best_deal['currency']}{best_deal['price']}** to {savings_text} compared to {highest_deal['store_name']}!"
            }
        else:
            # If all are unavailable, clear results list to trigger "product not available in this platform" fallback
            external_results = []
        
    return render_template(
        'products/list.html',
        products=products_with_prices,
        categories=categories,
        selected_category=category,
        search_query=query,
        external_results=external_results,
        suggestion=suggestion
    )

@products_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add():
    # Fetch stores to populate form fields dynamically inside forms.py constructor
    stores = Store.query.all()
    form = ProductForm()
    
    if form.validate_on_submit():
        product = Product(
            name=form.name.data,
            category=form.category.data,
            image_url=form.image_url.data or None,
            description=form.description.data or None
        )
        db.session.add(product)
        # Flush to get the product ID
        db.session.flush()
        
        for store in stores:
            price_val = getattr(form, f'price_{store.id}').data
            url_val = getattr(form, f'url_{store.id}').data
            if price_val is not None:
                new_price = ProductPrice(
                    product_id=product.id,
                    store_id=store.id,
                    price=float(price_val),
                    product_url=url_val or None
                )
                db.session.add(new_price)
                
        db.session.commit()
        flash(f'Product "{product.name}" created successfully!', 'success')
        return redirect(url_for('products.list_products'))
        
    return render_template('products/add.html', title='Add Product', form=form, stores=stores)

@products_bp.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit(product_id):
    product = Product.query.get_or_404(product_id)
    stores = Store.query.all()
    price_map = {p.store_id: p for p in product.prices}
    
    form = ProductForm()
    
    if request.method == 'GET':
        form.name.data = product.name
        form.category.data = product.category
        form.image_url.data = product.image_url
        form.description.data = product.description
        
        for store in stores:
            if store.id in price_map:
                p_entry = price_map[store.id]
                price_field = getattr(form, f'price_{store.id}', None)
                if price_field:
                    price_field.data = p_entry.price
                url_field = getattr(form, f'url_{store.id}', None)
                if url_field:
                    url_field.data = p_entry.product_url

    if form.validate_on_submit():
        product.name = form.name.data
        product.category = form.category.data
        product.image_url = form.image_url.data or None
        product.description = form.description.data or None
        
        for store in stores:
            price_val = getattr(form, f'price_{store.id}').data
            url_val = getattr(form, f'url_{store.id}').data
            
            if price_val is not None:
                if store.id in price_map:
                    # Update price & URL
                    price_map[store.id].price = float(price_val)
                    price_map[store.id].product_url = url_val or None
                else:
                    # Add price & URL
                    new_price = ProductPrice(
                        product_id=product.id,
                        store_id=store.id,
                        price=float(price_val),
                        product_url=url_val or None
                    )
                    db.session.add(new_price)
            else:
                # Delete existing price if cleared
                if store.id in price_map:
                    db.session.delete(price_map[store.id])
                    
        db.session.commit()
        flash(f'Product "{product.name}" updated successfully!', 'success')
        return redirect(url_for('products.compare', product_id=product.id))
        
    return render_template('products/edit.html', title='Edit Product', form=form, product=product, stores=stores)

@products_bp.route('/products/<int:product_id>')
@login_required
def compare(product_id):
    product = Product.query.get_or_404(product_id)
    # Sort prices from lowest to highest
    prices = ProductPrice.query.filter_by(product_id=product.id).order_by(ProductPrice.price.asc()).all()
    lowest_price_id = prices[0].id if prices else None
    
    return render_template(
        'products/compare.html',
        product=product,
        prices=prices,
        lowest_price_id=lowest_price_id
    )

@products_bp.route('/products/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete(product_id):
    product = Product.query.get_or_404(product_id)
    name = product.name
    db.session.delete(product)
    db.session.commit()
    flash(f'Product "{name}" deleted successfully.', 'warning')
    return redirect(url_for('products.list_products'))

@products_bp.route('/products/<int:product_id>/scrape', methods=['POST'])
@login_required
def scrape_prices(product_id):
    from app.scraper import scrape_price_from_url
    product = Product.query.get_or_404(product_id)
    
    updated_count = 0
    failed_count = 0
    
    for price_entry in product.prices:
        if price_entry.product_url:
            scraped_val = scrape_price_from_url(price_entry.product_url, price_entry.price)
            if scraped_val is not None:
                price_entry.price = scraped_val
                updated_count += 1
            else:
                failed_count += 1
                
    if updated_count > 0:
        db.session.commit()
        flash(f'Successfully synced {updated_count} store price(s) in real-time!', 'success')
    else:
        if failed_count > 0:
            flash('Real-time scraping request failed. Please check your URLs.', 'danger')
        else:
            flash('No product links available to perform real-time scraping.', 'info')
            
    return redirect(url_for('products.compare', product_id=product.id))
