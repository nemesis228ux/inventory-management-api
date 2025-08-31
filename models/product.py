from sqlalchemy.orm import relationship

from extensions import db

class Product(db.Model):
  
  __tablename__='products'

  id = db.Column(db.Integer, primary_key=True, index=True)
  name = db.Column(db.String(100), unique=True, index=True, nullable=False)
  description = db.Column(db.String(100), index=True, nullable=False)
  price = db.Column(db.Float, nullable=False, index=True)
  
  category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))

  category = relationship("Category", back_populates="products")
  stocks = relationship("Stock", back_populates="product")
  movements = relationship("Movement", back_populates="product")
