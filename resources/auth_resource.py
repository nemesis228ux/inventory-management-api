from flask_restful import Resource
from models.user import User
from extensions import db, jwt
from schemas.user_schema import UserSchema
from flask import request
from marshmallow.exceptions import ValidationError
from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token




### Register
class RegisterResource(Resource):
  
  user_schema = UserSchema()

  def post(self):
    
    try:
      new_user_data = self.user_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    new_user = User(
      username = new_user_data["username"],
    )
    
    new_user.set_password(new_user_data["password"]) #on hash passwd et on met dans password_hash

    db.session.add(new_user)
    db.session.commit()
    return self.user_schema.dump(new_user), 201 # return id + username a cause de: password = fields.String(load_only=True, required=True)


### Login 
class LoginResource(Resource):
  
  user_schema = UserSchema()

  def post(self):
    
    try:
      new_user_data = self.user_schema.load(request.json)
    except ValidationError as err:
      return {"message": "ValidationError", "errors": err.messages}, 400

    user = User.query.filter_by(username = new_user_data["username"]).first()

    if not user or not user.check_password(new_user_data["password"]):
      return {"message": "Invalid username or password"}, 401

    # creer un token si connexion Ok
    access_token = create_access_token(identity=str(user.id))
    return {"access_token": access_token}, 200