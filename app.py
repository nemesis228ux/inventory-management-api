from flask import Flask 
from flask_restful import Api
import pymysql


from config import Config
from extensions import db, ma, jwt
from models.stock import Stock
from models.product import Product
from models.category import Category
from models.movement import Movement
from models.warehouse import Warehouse
from resources.category_resource import CategoryResource
from resources.product_resource import ProductResource 
from resources.warehouse_resource import WarehouseResource
from resources.stock_resource import StockResource
from resources.movement_resource import MovementResource
from resources.auth_resource import RegisterResource, LoginResource



def create_app():
  
  app = Flask(__name__)
  app.config.from_object(Config)

  db.init_app(app)
  ma.init_app(app)
  jwt.init_app(app)
  api = Api(app)
  
  api.add_resource(CategoryResource, "/categories", "/categories/<int:category_id>")
  api.add_resource(ProductResource, "/products", "/products/<int:product_id>")
  api.add_resource(WarehouseResource, "/warehouses", "/warehouses/<int:warehouse_id>")
  api.add_resource(StockResource, "/stocks", "/stocks/<int:stock_id>")
  api.add_resource(MovementResource, "/movements", "/movements/<int:movement_id>")
  api.add_resource(RegisterResource, "/register")
  api.add_resource(LoginResource, "/login")
  

  return app


if __name__ == "__main__":
    
    app = create_app()

    with app.app_context():
            
      conn = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='inventory_management'
      )
      conn.close()
      print('Connexion reussi.')

      db.create_all() # pour creer les tables
      

      # --- Catégories ---
      if not Category.query.all():
          category1 = Category(name='Mode')
          category2 = Category(name='Électronique')
          db.session.add_all([category1, category2])
          db.session.commit()

      # --- Produits ---
      if not Product.query.all():
          product1 = Product(name='Chemise', description='Une belle chemise', price=20.56, category_id=category1.id)
          product2 = Product(name='Ordinateur', description='PC portable performant', price=1200.0, category_id=category2.id)
          db.session.add_all([product1, product2])
          db.session.commit()

      # --- Entrepôts ---
      if not Warehouse.query.all():
          warehouse1 = Warehouse(name='Entrepôt Central', location='Paris')
          warehouse2 = Warehouse(name='Entrepôt Sud', location='Marseille')
          db.session.add_all([warehouse1, warehouse2])
          db.session.commit()

      # --- Stocks ---
      if not Stock.query.all():
          stock1 = Stock(quantity=50, product_id=product1.id, warehouse_id=warehouse1.id)
          stock2 = Stock(quantity=30, product_id=product2.id, warehouse_id=warehouse2.id)
          db.session.add_all([stock1, stock2])
          db.session.commit()

      # --- Mouvements ---
      if not Movement.query.all():
          movement1 = Movement(type='entrée', quantity=50, date='2025-08-16', product_id=product1.id, warehouse_id=warehouse1.id)
          movement2 = Movement(type='entrée', quantity=30, date='2025-08-16', product_id=product2.id, warehouse_id=warehouse2.id)
          db.session.add_all([movement1, movement2])
          db.session.commit()
      
      if len(Movement.query.all()) > 3:
        product1 = Product.query.filter_by(name='Chemise').first() 
        warehouse1 = Warehouse.query.filter_by(location='Paris').first()
        movement3 = Movement(type='sortie', quantity=12, date='2025-08-18', product_id=product1.id, warehouse_id=warehouse1.id)
        db.session.add(movement3)
        stock1 = Stock.query.filter_by(product_id=1).first()
        stock1.quantity -= movement3.quantity
        db.session.commit()
      
      print("Toutes les données ont été insérées !")
    
    app.run(debug=True)

