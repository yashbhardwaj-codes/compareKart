import sys
from app import create_app, db
from app.models import User, Product, Store, ProductPrice

def seed_database():
    app = create_app()
    with app.app_context():
        # Create database tables
        db.create_all()
        print("Database tables created.")

        # Check if stores already exist to avoid duplicate seeding
        if Store.query.first():
            print("Database already contains data. Skipping seeding.")
            return

        # 1. Seed Stores
        stores_data = [
            {"name": "Amazon", "logo_url": "https://upload.wikimedia.org/wikipedia/commons/a/a9/Amazon_logo.svg"},
            {"name": "Walmart", "logo_url": "https://upload.wikimedia.org/wikipedia/commons/c/ca/Walmart_logo.svg"},
            {"name": "Best Buy", "logo_url": "https://upload.wikimedia.org/wikipedia/commons/f/f5/Best_Buy_Logo.svg"},
            {"name": "Target", "logo_url": "https://upload.wikimedia.org/wikipedia/commons/c/c5/Target_Corporation_logo.svg"},
            {"name": "Flipkart", "logo_url": ""},
            {"name": "Myntra", "logo_url": ""}
        ]
        stores = []
        for s in stores_data:
            store = Store(name=s["name"], logo_url=s["logo_url"])
            db.session.add(store)
            stores.append(store)
        
        # Flush to get store IDs
        db.session.flush()
        print(f"Seeded {len(stores)} stores.")

        # 2. Seed Default Users
        admin_user = User(username="admin", email="admin@comparekart.com", role="admin")
        admin_user.set_password("Admin@123")
        db.session.add(admin_user)

        normal_user = User(username="user", email="user@comparekart.com", role="user")
        normal_user.set_password("password123")
        db.session.add(normal_user)
        print("Seeded default users: admin (admin@comparekart.com / Admin@123) and user (user@comparekart.com / password123)")

        # 3. Seed Products
        products_data = [
            {
                "name": "PlayStation 5 Slim (Digital Edition)",
                "category": "Electronics",
                "image_url": "/static/images/playstation5.jpg",
                "description": "Experience lightning-fast loading with an ultra-high speed SSD, deeper immersion with support for haptic feedback, adaptive triggers, and 3D Audio.",
                "prices": {
                    "Amazon": {"price": 399.99, "url": "https://www.amazon.com/PlayStation-5-Console-Slim-Digital/dp/B0CKF6Z5S1"},
                    "Walmart": {"price": 399.00, "url": "https://www.walmart.com/ip/PlayStation-5-Digital-Edition-Slim/5113170701"},
                    "Best Buy": {"price": 399.99, "url": "https://www.bestbuy.com/site/sony-playstation-5-digital-edition-slim/6566032.p"},
                    "Target": {"price": 449.99, "url": "https://www.target.com/p/playstation-5-digital-edition-slim-console/-/A-89988220"}
                }
            },
            {
                "name": "Apple iPhone 15 Pro Max (256GB, Titanium)",
                "category": "Mobile Phones",
                "image_url": "/static/images/iphone15.jpg",
                "description": "Forged in titanium and featuring the groundbreaking A17 Pro chip, a customizable Action button, and the most powerful iPhone camera system ever.",
                "prices": {
                    "Amazon": {"price": 1199.99, "url": "https://www.amazon.com/Apple-iPhone-Pro-Max-256GB/dp/B0CHX5R4CH"},
                    "Walmart": {"price": 1099.00, "url": "https://www.walmart.com/ip/Apple-iPhone-15-Pro-Max/51121919"},
                    "Best Buy": {"price": 1199.00, "url": "https://www.bestbuy.com/site/apple-iphone-15-pro-max-256gb/6525418.p"},
                    "Target": {"price": 1199.99, "url": "https://www.target.com/p/apple-iphone-15-pro-max/-/A-89849202"}
                }
            },
            {
                "name": "Sony WH-1000XM5 Wireless Headphones",
                "category": "Audio",
                "image_url": "/static/images/sonyheadphones.jpg",
                "description": "Industry leading noise canceling wireless over-ear headphones with Alexa Built-in, built-in mic for clear calls, and up to 30 hours of battery life.",
                "prices": {
                    "Amazon": {"price": 348.00, "url": "https://www.amazon.com/Sony-WH-1000XM5-Headphones-Auto-Optimizing-Black/dp/B09XS7JWHH"},
                    "Walmart": {"price": 349.99, "url": "https://www.walmart.com/ip/Sony-WH-1000XM5-Wireless-Noise-Canceling-Over-Ear-Headphones/54659220"},
                    "Best Buy": {"price": 329.99, "url": "https://www.bestbuy.com/site/sony-wh-1000xm5-wireless-noise-canceling-over-the-ear-headphones/6505187.p"}
                }
            },
            {
                "name": "Nintendo Switch – OLED Model w/ White Joy-Con",
                "category": "Electronics",
                "image_url": "/static/images/nintendoswitch.jpg",
                "description": "Features a vibrant 7-inch OLED screen, a wide adjustable stand, a dock with a wired LAN port, 64 GB of internal storage, and enhanced audio.",
                "prices": {
                    "Amazon": {"price": 349.00, "url": "https://www.amazon.com/Nintendo-Switch-OLED-Model-Joy-Con/dp/B098RK85SS"},
                    "Walmart": {"price": 329.00, "url": "https://www.walmart.com/ip/Nintendo-Switch-OLED-Model-w-White-Joy-Con/253953507"},
                    "Best Buy": {"price": 349.99, "url": "https://www.bestbuy.com/site/nintendo-switch-oled-model-w-white-joy-con/6470923.p"},
                    "Target": {"price": 349.99, "url": "https://www.target.com/p/nintendo-switch-oled-model-with-white-joy-con/-/A-83755490"}
                }
            },
            {
                "name": "Samsung Galaxy S24 Ultra (256GB)",
                "category": "Mobile Phones",
                "image_url": "/static/images/samsung_s24.jpg",
                "description": "Welcome to the era of mobile AI. With Galaxy S24 Ultra in your hands, you can unleash whole new levels of creativity, productivity and possibility.",
                "prices": {
                    "Amazon": {"price": 1299.99, "url": "https://www.amazon.com/Samsung-Galaxy-Ultra-Cell-Phone/dp/B0CSD8KD6P"},
                    "Walmart": {"price": 1199.00, "url": "https://www.walmart.com/ip/Samsung-Galaxy-S24-Ultra/51128394"},
                    "Best Buy": {"price": 1299.99, "url": "https://www.bestbuy.com/site/samsung-galaxy-s24-ultra-256gb/6568725.p"},
                    "Target": {"price": 1299.99, "url": "https://www.target.com/p/samsung-galaxy-s24-ultra/-/A-89948292"}
                }
            },
            {
                "name": "Apple MacBook Air 13-inch M3 (2024)",
                "category": "Electronics",
                "image_url": "/static/images/macbook_air.jpg",
                "description": "The M3 chip brings even greater capabilities to the superportable 13-inch MacBook Air. With up to 18 hours of battery life, you can take it anywhere.",
                "prices": {
                    "Amazon": {"price": 1099.00, "url": "https://www.amazon.com/Apple-2024-MacBook-13-inch-Laptop/dp/B0CX221Z3H"},
                    "Best Buy": {"price": 999.00, "url": "https://www.bestbuy.com/site/apple-macbook-air-13-inch-laptop-m3-chip/6565637.p"},
                    "Target": {"price": 1099.00, "url": "https://www.target.com/p/apple-macbook-air-13-inch-m3/-/A-89932029"}
                }
            },
            {
                "name": "Nike Air Max 270 Sneakers",
                "category": "Footwear",
                "image_url": "/static/images/nike_airmax.jpg",
                "description": "Nike's first lifestyle Air Max brings you style, comfort and big attitude. Inspired by Air Max icons, it showcases Nike's greatest innovation.",
                "prices": {
                    "Amazon": {"price": 159.99, "url": "https://www.amazon.com/Nike-Air-Max-270-Running/dp/B078HF4TL3"},
                    "Walmart": {"price": 149.00, "url": "https://www.walmart.com/ip/Nike-Air-Max-270-Mens-Shoes/511938171"},
                    "Target": {"price": 160.00, "url": "https://www.target.com/p/nike-air-max-270/-/A-89938210"}
                }
            },
            {
                "name": "Adidas 3-Stripes Essentials Hoodie",
                "category": "Apparel",
                "image_url": "/static/images/adidas_hoodie.jpg",
                "description": "A classic fleece hoodie featuring the iconic 3-Stripes down the sleeves. Soft cotton-blend construction offers cozy warmth for everyday wear.",
                "prices": {
                    "Amazon": {"price": 54.99, "url": "https://www.amazon.com/adidas-Essentials-3-Stripes-Fleece-Hoodie/dp/B087D25H99"},
                    "Walmart": {"price": 45.00, "url": "https://www.walmart.com/ip/adidas-Men-s-Fleece-3-Stripes-Hoodie/829103820"},
                    "Target": {"price": 55.00, "url": "https://www.target.com/p/adidas-3-stripes-hoodie/-/A-89920192"}
                }
            },
            {
                "name": "Levi's 501 Original Fit Denim Jeans",
                "category": "Apparel",
                "image_url": "/static/images/levis_jeans.jpg",
                "description": "The blueprint for every pair of jeans in existence — classic straight leg, button fly, and signature copper rivet hardware.",
                "prices": {
                    "Amazon": {"price": 69.50, "url": "https://www.amazon.com/Levis-Original-Jeans-Dark-Stonewash/dp/B0018OKX4E"},
                    "Walmart": {"price": 59.99, "url": "https://www.walmart.com/ip/Levi-s-Men-s-501-Original-Fit-Jeans/101938290"},
                    "Target": {"price": 69.99, "url": "https://www.target.com/p/levi-s-501-original/-/A-89930219"}
                }
            },
            {
                "name": "Instant Pot Duo 7-in-1 Multi-Cooker",
                "category": "Home & Kitchen",
                "image_url": "/static/images/instant_pot.jpg",
                "description": "One of America's most loved multi-cookers. Easy, fast, and versatile — replaces 7 kitchen appliances including pressure cooker, slow cooker, and rice cooker.",
                "prices": {
                    "Amazon": {"price": 89.99, "url": "https://www.amazon.com/Instant-Pot-Multi-Use-Programmable-Pressure/dp/B00FLYWNYQ"},
                    "Walmart": {"price": 79.00, "url": "https://www.walmart.com/ip/Instant-Pot-Duo-6-Quart-7-in-1-Multi-Use-Pressure-Cooker/54316223"},
                    "Target": {"price": 89.99, "url": "https://www.target.com/p/instant-pot-duo-6qt/-/A-52541802"}
                }
            },
            {
                "name": "Oversized Cotton T-Shirt",
                "category": "Apparel",
                "image_url": "/static/images/oversized_tshirt.jpg",
                "description": "Premium 100% heavyweight cotton t-shirt with a relaxed, dropped-shoulder oversized fit. Perfect for casual streetwear style.",
                "prices": {
                    "Amazon": {"price": 29.99, "url": "https://www.amazon.com/Oversized-T-Shirt-Heavyweight-Streetwear-Drop/dp/B0CKD83KD1"},
                    "Walmart": {"price": 24.99, "url": "https://www.walmart.com/ip/Oversized-T-Shirt"},
                    "Flipkart": {"price": 799.00, "url": "https://www.flipkart.com/search?q=oversized+t+shirt"},
                    "Myntra": {"price": 899.00, "url": "https://www.myntra.com/oversized-t-shirt"}
                }
            }
        ]

        store_map = {store.name: store.id for store in stores}

        for prod in products_data:
            product = Product(
                name=prod["name"],
                category=prod["category"],
                image_url=prod["image_url"],
                description=prod["description"]
            )
            db.session.add(product)
            db.session.flush() # Get product ID

            for store_name, price_info in prod["prices"].items():
                if store_name in store_map:
                    prod_price = ProductPrice(
                        product_id=product.id,
                        store_id=store_map[store_name],
                        price=price_info["price"],
                        product_url=price_info["url"]
                    )
                    db.session.add(prod_price)

        db.session.commit()
        print("Database seeded with sample products and prices.")

if __name__ == "__main__":
    seed_database()
