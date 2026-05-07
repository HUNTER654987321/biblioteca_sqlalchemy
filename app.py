from flask import Flask
from flask_sqlalchemy import SQLAlchemy 
from model import db, Autor, Libro, Genero
from crud import insertar_datos, consultar_datos, actualizar_datos, eliminar_datos

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///libreria.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

if __name__ == "__main__":
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("Base de datos creada correctamente.")

        insertar_datos(app, db)
        consultar_datos(app)

        actualizar_datos(app, db, 1, "Nuevo titulo del libro")
        consultar_datos(app)

        eliminar_datos(app, db, 2)
        consultar_datos(app)
