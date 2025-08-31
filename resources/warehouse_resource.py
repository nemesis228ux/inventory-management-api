from flask_restful import Resource
from flask import request
from marshmallow.exceptions import ValidationError
from models.warehouse import Warehouse
from extensions import db
from schemas import *
from flask_jwt_extended import jwt_required


class WarehouseResource(Resource):
  
  warehouse_schema = WarehouseSchema()
  warehouse_patch_schema = WarehouseSchema(partial=True)
  all_warehouse_schema = WarehouseSchema(many=True)


  ## requette GET
  def get(self, warehouse_id=None):

    if warehouse_id: 
      warehouse = Warehouse.query.get_or_404(warehouse_id) 
      return self.warehouse_schema.dump(warehouse), 200

    else:
      all_warehouse = Warehouse.query.all()
      return self.all_warehouse_schema.dump(all_warehouse)


  ## requette POST
  @jwt_required()
  def post(self):
    
    try:
      new_warehouse_data = self.warehouse_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    new_warehouse = Warehouse(
      name = new_warehouse_data["name"],
      location = new_warehouse_data["location"]
    )
    
    db.session.add(new_warehouse)
    db.session.commit()
    return self.warehouse_schema.dump(new_warehouse), 201


  ## requette PUT
  @jwt_required()
  def put(self, warehouse_id):
    
    try:
      new_warehouse_data = self.warehouse_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    warehouse = Warehouse.query.get_or_404(warehouse_id)

    for key, value in new_warehouse_data.items():
      if value is not None:
        setattr(warehouse, key, value)
    
    db.session.commit()
    return self.warehouse_schema.dump(warehouse), 201


  ## requette PATCH
  @jwt_required()
  def patch(self, warehouse_id):
    
    try:
      new_warehouse_data = self.warehouse_patch_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    warehouse = Warehouse.query.get_or_404(warehouse_id)

    for key, value in new_warehouse_data.items():
      if value is not None:
        setattr(warehouse, key, value)
    
    db.session.commit()
    return self.warehouse_schema.dump(warehouse), 201


  ## requette DELETE
  @jwt_required()
  def delete(self, warehouse_id):
    
    warehouse = Warehouse.query.get_or_404(warehouse_id)
    db.session.delete(warehouse)
    db.session.commit()
    return '', 204