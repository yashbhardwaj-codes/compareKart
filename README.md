# compareKart
# CompareKart 🛒

CompareKart is a Flask-based Price Comparison Web Application that allows users to compare products from multiple stores, manage wishlists, and explore product pricing through a secure role-based system.

## Features

### User Features
- User Registration & Login
- Product Search
- Product Comparison
- Product Details View
- Wishlist Management
- Responsive Interface

### Admin Features
- Add Products
- Edit Products
- Delete Products
- Manage Product Catalog
- Dashboard Analytics
- Role-Based Access Control (RBAC)

## Tech Stack

### Backend
- Python
- Flask
- SQLAlchemy
- Flask-Login

### Database
- SQLite

### Frontend
- HTML5
- CSS3
- Bootstrap 5

## Database Structure

### Users
- id
- username
- email
- password_hash
- role

### Products
- id
- name
- category
- description
- image_url

### Stores
- id
- store_name

### Product Prices
- id
- product_id
- store_id
- price

## Security Features

- Password Hashing
- Session Authentication
- Role-Based Access Control
- Admin Route Protection
- 403 Unauthorized Access Handling

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/comparekart.git
cd comparekart
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Application will start at:

```text
http://127.0.0.1:5000
```

## Admin Credentials

```text
Email: admin@comparekart.com
Password: Admin@123
```

## Project Highlights

- Full-Stack Flask Application
- SQLite Database Integration
- Authentication & Authorization
- Product Comparison Engine
- Admin/User Role Management
- Clean Modular Architecture

## Future Improvements

- Real-time Price APIs
- Price History Tracking
- Product Reviews
- Email Notifications
- Advanced Analytics Dashboard

## Author

Yash Bhardwaj

GitHub:
https://github.com/yashbhardwaj-codes