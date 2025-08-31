from flask_restful import Resource
from marshmallow.exceptions import ValidationError
from extensions import db
from flask import request
from models.product import Product
from schemas import *
from flask_jwt_extended import jwt_required


class ProductResource(Resource):
  
  product_schema = ProductSchema()
  product_patch_schema = ProductSchema(partial=True)
  all_product_schema = ProductSchema(many=True)
  
  ## requette GET
  def get(self, product_id=None):

    if product_id:
      product = Product.query.get_or_404(product_id)
      return self.product_schema.dump(product), 200

    else:
      all_products = Product.query.all()
      return self.all_product_schema.dump(all_products)


  ## requette POST
  @jwt_required()
  def post(self):
    
    try:
      new_product_data = self.product_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    new_product = Product(
      name = new_product_data["name"],
      description = new_product_data["description"],
      price = new_product_data["price"],
      category_id = new_product_data["category_id"]
    )
    
    db.session.add(new_product)
    db.session.commit()

    return self.product_schema.dump(new_product), 201


  ## requette PUT
  @jwt_required()
  def put(self, product_id):
    
    try:
      new_product_data = self.product_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    product = Product.query.get_or_404(product_id)

    for key, value in new_product_data.items():
      if value is not None:
        setattr(product, key, value)
    
    db.session.commit()

    return self.product_schema.dump(product), 201


  ## requette PATCH
  @jwt_required()
  def patch(self, product_id):
    
    try:
      new_product_data = self.product_patch_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    product = Product.query.get_or_404(product_id)

    for key, value in new_product_data.items():
      if value is not None:
        setattr(product, key, value)
    
    db.session.commit()

    return self.product_schema.dump(product), 201


  ## requette DELETE
  @jwt_required()
  def delete(self, product_id):

    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()

    return '', 204