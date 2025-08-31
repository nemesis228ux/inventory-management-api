from sqlalchemy.orm import relationship

from extensions import db

class Category(db.Model):
  
  __tablename__='categories'

  id = db.Column(db.Integer, primary_key=True, index=True)
  name = db.Column(db.String(100), unique=True, index=True, nullable=False)
  
  products = relationship("Product", back_populates="category")
  