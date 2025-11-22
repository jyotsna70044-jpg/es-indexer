from flask import Flask, jsonify, request
from models import db, Product, Category  # Assuming models are in a separate file

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'  # Example: SQLite
db.init_app(app)


@app.route('/search')
def search():
    page = int(request.args.get('page', 0))
    page = 1 if page < 1 else page
    size = int(request.args.get('size', 1))
    start = (page - 1) * size
    end = page * size

    products = Product.query.slice(start, end).all()
    return jsonify([{'id': p.id, 'name': p.name, 'price': p.price, 'description': p.description} for p in products])


@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([{'id': p.id, 'name': p.name, 'price': p.price, 'description': p.description} for p in products])

    # @app.route('/product', methods=['POST'])
    # def add_product():
    #     data = request.get_json()
    #     new_product = Product(name=data['name'], price=data['price'], description=data.get('description'))
    #     db.session.add(new_product)
    #     db.session.commit()
    #     return jsonify({'message': 'Product added successfully!'}), 201


@app.route('/products', methods=['POST'])
def add_product():
    products = request.get_json()
    for product in products:
        new_product = Product(name=product['name'], price=product['price'], description=product.get('description'))
        db.session.add(new_product)
        db.session.commit()
    return jsonify({'message': 'Product added successfully!'}), 201


# Add more routes for specific product by ID, update, delete, categories, users, orders, etc.
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Creates tables based on your models
    app.run(debug=True)
