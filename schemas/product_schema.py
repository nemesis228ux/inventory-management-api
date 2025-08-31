from extensions import ma
from models.product import Product


class ProductSchema(ma.SQLAlchemyAutoSchema):
  
  class Meta:
    model = Product
    include_fk = True
    
  id = ma.auto_field()
  name = ma.auto_field()
  description = ma.auto_field()
  price = ma.auto_field()

  movements = ma.Nested("MovementSchema", only=("id", "type", "quantity"), many=True)
  stocks = ma.Nested("StockSchema", only=("id", "quantity", "warehouse_id"), many=True)

