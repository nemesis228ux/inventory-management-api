from sqlalchemy.orm import relationship

from extensions import db

class Warehouse(db.Model):
  
  __tablename__='warehouses'

  id = db.Column(db.Integer, primary_key=True, index=True)
  name = db.Column(db.String(100), unique=True, index=True, nullable=False)
  location = db.Column(db.String(100), index=True, nullable=False)
 
  stocks = relationship("Stock", back_populates="warehouse")
  movements = relationship("Movement", back_populates="warehouse")