from app import create_app
from seed import seed_database

app = create_app()

if __name__ == '__main__':
    # Initialize and seed database if it's the first time running
    seed_database()
    
    # Launch Flask development server
    print("Launching CompareKart on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
