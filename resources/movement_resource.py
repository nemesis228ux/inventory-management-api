from flask_restful import Resource
from marshmallow.exceptions import ValidationError
from extensions import db
from flask import request
from models.movement import Movement
from schemas import *
from flask_jwt_extended import jwt_required


class MovementResource(Resource) :
  
  movement_schema = MovementSchema()
  movement_patch_schema = MovementSchema(partial=True)
  all_movement_schema = MovementSchema(many=True)

  ## requette GET
  def get(self, movement_id=None):
    
    if movement_id:
      movement =  Movement.query.get_or_404(movement_id)
      return self.movement_schema.dump(movement)

    else :
      all_movements = Movement.query.all()
      return self.all_movement_schema.dump(all_movements)


  ## requette POST
  @jwt_required()
  def post(self):
    
    try:
      new_movement_data = self.movement_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    new_movement = Movement(
      type = new_movement_data['type'],
      quantity = new_movement_data["quantity"],
      date = new_movement_data["date"],
      warehouse_id = new_movement_data["warehouse_id"],
      product_id = new_movement_data["product_id"]
    )
    
    db.session.add(new_movement)
    db.session.commit()
    return self.movement_schema.dump(new_movement), 201


  ## requette PUT
  @jwt_required()
  def put(self, movement_id):
    
    try:
      new_movement_data = self.movement_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    movement = Movement.query.get_or_404(movement_id)

    for key, value in new_movement_data.items():
      if value is not None:
        setattr(movement, key, value)
    
    db.session.commit()
    return self.movement_schema.dump(movement), 201


  ## requette PATCH
  @jwt_required()
  def patch(self, movement_id):
    
    try:
      new_movement_data = self.movement_patch_schema.load(request.json)
    except ValidationError as err:
      return {"message": "VAlidationError", "errors": err.messages}, 400

    movement = Movement.query.get_or_404(movement_id)

    for key, value in new_movement_data.items():
      if value is not None:
        setattr(movement, key, value)
    
    db.session.commit()
    return self.movement_schema.dump(movement), 201
  
  
  ## requette DELETE
  @jwt_required()
  def delete(self, movement_id):
    
    movement = Movement.query.get_or_404(movement_id)
    db.session.delete(movement)
    db.session.commit()
    return '', 204