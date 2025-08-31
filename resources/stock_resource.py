from flask_restful import Resource
from marshmallow.exceptions import ValidationError
from extensions import db
from flask import request
from models.stock import Stock
from schemas import *
from flask_jwt_extended import jwt_required


class StockResource(Resource) :
  
  stock_schema = StockSchema()
  stock_patch_schema = StockSchema(partial=True)
  all_stock_schema = StockSchema(many=True)

  ## requette GET
  def get(self, stock_id=None):
    
    if stock_id:
      stock =  Stock.query.get_or_404(stock_id)
      return self.stock_schema.dump(stock)

    else :
      all_stocks = Stock.query.all()
      return self.all_stock_schema.dump(all_stocks)


  ## requette POST
  @jwt_required()
  def post(self):
    
    try:
      new_stock_data = self.stock_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    new_stock = Stock(
      quantity = new_stock_data["quantity"],
      warehouse_id = new_stock_data["warehouse_id"],
      product_id = new_stock_data["product_id"]
    )
    
    db.session.add(new_stock)
    db.session.commit()
    return self.stock_schema.dump(new_stock), 201


  ## requette PUT
  @jwt_required()
  def put(self, stock_id):
    
    try:
      new_stock_data = self.stock_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    stock = Stock.query.get_or_404(stock_id)

    for key, value in new_stock_data.items():
      if value is not None:
        setattr(stock, key, value)
    
    db.session.commit()
    return self.stock_schema.dump(stock), 201


  ## requette PATCH
  @jwt_required()
  def patch(self, stock_id):
    
    try:
      new_stock_data = self.stock_patch_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    stock = Stock.query.get_or_404(stock_id)

    for key, value in new_stock_data.items():
      if value is not None:
        setattr(stock, key, value)
    
    db.session.commit()
    return self.stock_schema.dump(stock), 201
  
  
  ## requette DELETE
  @jwt_required()
  def delete(self, stock_id):
    
    stock = Stock.query.get_or_404(stock_id)
    db.session.delete(stock)
    db.session.commit()
    return '', 204