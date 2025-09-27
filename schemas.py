from flask_marshmallow import Marshmallow
from marshmallow import fields, validate
from models import User, Order, Product

ma = Marshmallow() 

# User Schema with Validation
class UserSchema(ma.SQLAlchemyAutoSchema):
    name = fields.String(required=True, validate=validate.Length(min=2))
    email = fields.Email(required=True)
    address = fields.String(validate=validate.Length(max=100))

    class Meta:
        model = User
        load_instance = True

#  Product Schema with Validation
class ProductSchema(ma.SQLAlchemyAutoSchema):
    product_name = fields.String(required=True, validate=validate.Length(min=3))
    price = fields.Float(required=True, validate=validate.Range(min=0.01))

    class Meta:
        model = Product
        load_instance = True

# Order Schema with Nested Products
class OrderSchema(ma.SQLAlchemyAutoSchema):
    products = ma.Nested(ProductSchema, many=True)

    class Meta:
        model = Order
        include_fk = True  # Ensures user_id is included
        load_instance = True
