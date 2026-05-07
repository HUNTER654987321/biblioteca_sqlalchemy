from model import Autor, Libro, Genero

def insertar_datos(app, db):
    with app.app_context():
        autor1 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiana")
        autor2 = Autor(nombre="Isabel Allende", nacionalidad="Chilena")
        autor3 = Autor(nombre="J.K. Rowling", nacionalidad="Britanica")

        g1 = Genero(nombre="Ficcion")
        g2 = Genero(nombre="Historia")
        g3 = Genero(nombre="Fantasia")
        g4 = Genero(nombre="Tecnologia")

        libro1 = Libro(titulo="Cien anos de soledad", anio=1967, autor=autor1, generos=[g1, g2])
        libro2 = Libro(titulo="La casa de los espiritus", anio=1982, autor=autor2, generos=[g1])
        libro3 = Libro(titulo="Harry Potter y la piedra filosofal", anio=1997, autor=autor3, generos=[g3])
        libro4 = Libro(titulo="Harry Potter y la camara secreta", anio=1998, autor=autor3, generos=[g3])
        libro5 = Libro(titulo="Introduccion a la informatica", anio=2005, autor=autor2, generos=[g4])

        db.session.add_all([autor1, autor2, autor3, g1, g2, g3, g4,
                            libro1, libro2, libro3, libro4, libro5])
        db.session.commit()
        print("Datos insertados correctamente.")

def consultar_datos(app):
    with app.app_context():
        print("\n--- Autores ---")
        for a in Autor.query.all():
            print(f"{a.id} - {a.nombre} ({a.nacionalidad})")
            for l in a.libros:
                generos = ", ".join([g.nombre for g in l.generos])
                print(f"   Libro: {l.titulo} ({l.anio}) | Generos: {generos}")

        print("\n--- Generos ---")
        for g in Genero.query.all():
            libros = ", ".join([l.titulo for l in g.libros])
            print(f"{g.id} - {g.nombre} | Libros: {libros}")

def actualizar_datos(app, db, libro_id, nuevo_titulo):
    with app.app_context():
        libro = Libro.query.get(libro_id)
        if libro:
            libro.titulo = nuevo_titulo
            db.session.commit()
            print(f"Libro {libro_id} actualizado a '{nuevo_titulo}'.")

def eliminar_datos(app, db, autor_id):
    with app.app_context():
        autor = Autor.query.get(autor_id)
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print(f"Autor {autor_id} eliminado junto con sus libros.")
