from extensions import ma
from models.category import Category


class CategorySchema(ma.SQLAlchemyAutoSchema):

  class Meta:
    model = Category

    
  id = ma.auto_field()
  name = ma.auto_field()
  
  products = ma.Nested("ProductSchema", only=("id", "name"), many=True)
    