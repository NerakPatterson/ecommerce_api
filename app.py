from flask import Flask
from models import db
from schemas import ma
from dotenv import load_dotenv
from routes.users import users_bp
from routes.products import products_bp
from routes.orders import orders_bp
from routes.products import products_bp

load_dotenv()



# Initialize Flask app
app = Flask(__name__)  # This must come first

# Configure MySQL database
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:<Password>@localhost/ecommerce_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions with app
db.init_app(app)
ma.init_app(app)  

# Import and register route blueprints
from routes.users import users_bp
from routes.products import products_bp
from routes.orders import orders_bp

app.register_blueprint(users_bp)
app.register_blueprint(products_bp)
app.register_blueprint(orders_bp)

# Create tables if they don't exist
with app.app_context():
    db.create_all()

# Run the app
if __name__ == '__main__':
    app.run()
