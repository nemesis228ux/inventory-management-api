from extensions import db
from flask import request
from flask_restful import Resource
from marshmallow.exceptions import ValidationError
from models.category import Category
from schemas import *
from flask_jwt_extended import jwt_required


class CategoryResource(Resource):
  
  category_schema = CategorySchema()
  all_category_schema = CategorySchema(many=True)
  category_patch_schema = CategorySchema(partial=True)

  
  ## requette GET
  
  def get(self, category_id=None):
    
    if category_id:
      
      category = Category.query.get_or_404(category_id)
      return self.category_schema.dump(category)

    else:
      
      all_categories = Category.query.all()
      return self.all_category_schema.dump(all_categories)


  ## requette POST
  @jwt_required()
  def post(self):
    try:
      new_category_data = self.category_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValdationError", "errors": err.messages}, 400

    
    new_category = Category(
      name = new_category_data["name"]
    )

    db.session.add(new_category)
    db.session.commit()

    return self.category_schema.dump(new_category), 201


  ## requette PUT
  @jwt_required()
  def put(self, category_id):
    try:
      new_category_data = self.category_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValdationError", "errors": err.messages}, 400

    category = Category.query.get_or_404(category_id)
    
    for key, value in new_category_data.items():
      if value is not None:
        setattr(category, key, value)

    db.session.commit()
    return self.category_schema.dump(category), 201


  ## requette PATCH
  @jwt_required()
  def patch(self, category_id):
    try:
      new_category_data = self.category_patch_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValdationError", "errors": err.messages}, 400

    category = Category.query.get_or_404(category_id)
    
    for key, value in new_category_data.items():
      if value is not None:
        setattr(category, key, value)

    db.session.commit()
    return self.category_schema.dump(category), 201


  ## requette DELETE
  @jwt_required()
  def delete(self, category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()

    return '', 204