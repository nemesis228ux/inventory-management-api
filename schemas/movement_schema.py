from extensions import ma
from models.movement import Movement


class MovementSchema(ma.SQLAlchemyAutoSchema):
  
  class Meta:
    model = Movement
    include_fk = True

  id = ma.auto_field()
  type = ma.auto_field()
  quantity = ma.auto_field()
  date = ma.auto_field()

  # warehouse = ma.Nested("WarehouseSchema", only=("id", "name", "location"))
  # product = ma.Nested("ProductSchema", only=("id", "name", "price"))

