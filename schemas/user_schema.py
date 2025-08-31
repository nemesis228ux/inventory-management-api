from models.user import User
from marshmallow import Schema, fields


class UserSchema(Schema):

  id = fields.Int(dump_only=True)
  username = fields.String(required=True)
  password = fields.String(load_only=True, required=True) # load_only --> on ne veut pas que 
                                                          #les mots de pass apparaissent 
                                                          #dan les reponses APIs