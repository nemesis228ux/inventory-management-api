from extensions import ma
from models.stock import Stock


class StockSchema(ma.SQLAlchemyAutoSchema):
  
  class Meta:
    model = Stock
    include_fk = True

  id = ma.auto_field()
  quantity = ma.auto_field()
  
  warehouse = ma.Nested("WarehouseSchema", only=("id", "name"))
  product = ma.Nested("ProductSchema", only=("id", "name"))
