from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Tabla intermedia N-M
libro_genero = db.Table("libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libro.id")),
    db.Column("genero_id", db.Integer, db.ForeignKey("genero.id"))
)

class Autor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    nacionalidad = db.Column(db.String(100))
    
    libros = db.relationship("Libro", backref="autor", cascade="all, delete")

class Libro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200))
    anio = db.Column(db.Integer)
    autor_id = db.Column(db.Integer, db.ForeignKey("autor.id"))
    
    generos = db.relationship("Genero", secondary=libro_genero, backref="libros")

class Genero(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
