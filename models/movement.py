from sqlalchemy.orm import relationship

from extensions import db

class Movement(db.Model):
  
  __tablename__='movements'

  id = db.Column(db.Integer, primary_key=True, index=True)
  type = db.Column(db.String(25), index=True, nullable=False)
  quantity = db.Column(db.Integer, index=True, nullable=False)
  date = db.Column(db.Date, nullable=False, index=True)
  
  warehouse_id = db.Column(db.Integer, db.ForeignKey("warehouses.id"))
  product_id = db.Column(db.Integer, db.ForeignKey("products.id"))

  warehouse = relationship("Warehouse", back_populates="movements")
  product = relationship("Product", back_populates="movements")