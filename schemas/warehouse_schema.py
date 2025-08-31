from extensions import ma
from models.warehouse import Warehouse


class WarehouseSchema(ma.SQLAlchemyAutoSchema):
  
  class Meta:
    model = Warehouse
    
  id = ma.auto_field()
  name = ma.auto_field()
  location = ma.auto_field()

  stocks = ma.Nested("StockSchema", only=("id", "quantity", "product_id"), many=True)
  movements = ma.Nested("MovementSchema", only=("id", "type", "product_id"), many=True)