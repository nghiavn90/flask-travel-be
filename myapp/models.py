from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from myapp import db, app


class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    description = Column(String(255), nullable=True)
    active = Column(Boolean, default=True)
    slug = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime)


class Category(BaseModel):
    __tablename__ = 'category'

    thumbnail = Column(String(255), nullable=False)
    products = relationship('Product', backref='category', lazy=True)
    suppliers = relationship('Supplier', backref='supplier', lazy=True)

    def __str__(self):
        return self.name


class Supplier(BaseModel):
    __tablename__ = 'supplier'

    phone = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    address = Column(String(255), nullable=True)
    thumbnail = Column(String(255), nullable=True)
    category_id = Column(Integer, ForeignKey(Category.id), nullable=False)
    products = relationship('Product', backref='supplier', lazy=True)

    def __str__(self):
        return self.name


class Product(BaseModel):
    __tablename__ = 'product'

    sku = Column(String(20), nullable=False)
    content = Column(String(255), nullable=True)
    price = Column(Integer, nullable=False)
    sale_price = Column(Integer, nullable=False)
    thumbnail = Column(String(255), nullable=True)
    images = Column(String(255), nullable=True)
    category_id = Column(Integer, ForeignKey(Category.id), nullable=False)
    supplier_id = Column(Integer, ForeignKey(Supplier.id), nullable=True)

    def __str__(self):
        return self.name


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True)
