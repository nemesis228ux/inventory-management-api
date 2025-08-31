from sqlalchemy.orm import relationship

from extensions import db

class Stock(db.Model):
  
  __tablename__='stocks'

  id = db.Column(db.Integer, primary_key=True, index=True)
  quantity = db.Column(db.Integer, nullable=False, index=True)

  warehouse_id = db.Column(db.Integer, db.ForeignKey("warehouses.id"))
  product_id = db.Column(db.Integer, db.ForeignKey("products.id"))

  warehouse = relationship("Warehouse", back_populates="stocks")
  product = relationship("Product", back_populates="stocks")