from . import db
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class books(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=0)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=True)
    borrows = db.relationship('Borrow', backref='book', lazy=True)

    def __repr__(self):
        return f"<Book {self.title} by {self.author}>"

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    username = db.Column(db.String(150), nullable=False)
    role  = db.Column(db.String(150), nullable=False) # 'user' or 'admin'

    def __repr__(self):
        return f"<User {self.username} role={self.role}>"


class category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    
    books = db.relationship('books', backref='category', lazy=True)

    def __repr__(self):
        return f"<Category {self.name}>"
    
    
