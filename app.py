from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app =Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///biblio.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db =SQLAlchemy(app)

#definicion de modelos

libro_genero =db.Table(
    "libro_genero",
    db.Column("libro_id",db.Integer, db.ForeignKey("libro.id"),primary_key=True),
    db.Column("genero_id",db.Integer, db.ForeignKey("genero.id"),primary_key=True)
)

class Autor(db.Model):
    __tablename__="autor"
    id=db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String(100),nullable=False)
    nacionalidad = db.Column(db.String(100))

    libros = db.relationship("Libro",back_populates='autores',cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Autor (nombre={self.nombre}, nac= {self.nacionalidad})>"

class Libro(db.Model):
    __tablename__="libro"
    id=db.Column(db.Integer,primary_key=True)
    titulo = db.Column(db.String(200),nullable=False)
    anio= db.Column(db.Integer)
    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'))

    autores = db.relationship('Autor',back_populates='libros')
    generos = db.relationship("Genero",secondary=libro_genero,back_populates="libros")

    def __repr__(self):
        return f"<Libro (Titulo={self.titulo})>"
    
class Genero(db.Model):
    __tablename__="genero"
    id = db.Column(db.Integer,primary_key=True)
    nombre_genero = db.Column(db.String(50),nullable=False)

    libros=db.relationship("Libro",secondary=libro_genero,back_populates="generos")

    def __repr__(self):
        return f"<Genero (Nombre={self.nombre_genero})>"
    
def init_db():
    with app.app_context():
        db.create_all()
        print("BASE DE DATOS CREADA EXITOSAMENTE")

def insertar_datos():
    with app.app_context(): 
        # 1. Autoerres nacionalidades
        a1 = Autor(nombre="Augusto Cespedes", nacionalidad="Boliviana")
        a2 = Autor(nombre="Marian Rojas Estapé", nacionalidad="Española")
        a3 = Autor(nombre="Dale Carnegie", nacionalidad="Estadounidense")
        a4 = Autor(nombre="Brian Tracy", nacionalidad="Canadiense")
        a5 = Autor(nombre="Robert Greene", nacionalidad="Estadounidense")

        # Generos
        g1 = Genero(nombre_genero="Desarrollo Personal")
        g2 = Genero(nombre_genero="Psicología")
        g3 = Genero(nombre_genero="Negocios y Liderazgo")
        g4 = Genero(nombre_genero="Estrategia")
        g5 = Genero(nombre_genero="Novela")
        g6 = Genero(nombre_genero="Historia y Relato")


        # Augusto Céspedes
        l1 = Libro(titulo="Sangre de Mestizos", anio=1936, autores=a1)
        l2 = Libro(titulo="Metal del Diablo", anio=1946, autores=a1)
        l3 = Libro(titulo="El dictador Suicida", anio=1956, autores=a1)
        
        # Marian Rojas Estapé
        l4 = Libro(titulo="Cómo hacer que te pasen cosas buenas", anio=2018, autores=a2)
        l5 = Libro(titulo="Encuentra tu persona vitamina", anio=2021, autores=a2)
        
        # Dale Carnegie
        l6 = Libro(titulo="Cómo ganar amigos e influir sobre las personas", anio=1936, autores=a3)
        l7 = Libro(titulo="Cómo suprimir las preocupaciones", anio=1948, autores=a3)
        
        # Brian Tracy
        l8 = Libro(titulo="Tráguese ese sapo", anio=2001, autores=a4)
        l9 = Libro(titulo="Metas", anio=2003, autores=a4)
        
        # Robert Greene
        l10 = Libro(titulo="Las 48 leyes del poder", anio=1998, autores=a5)
        l11 = Libro(titulo="Maestría", anio=2012, autores=a5)

        # 4.(Relación N:M) 
        l1.generos.extend([g5, g6])
        l2.generos.append(g5)
        l3.generos.append(g6)
        
        l4.generos.extend([g1, g2])
        l5.generos.extend([g1, g2])
        
        l6.generos.extend([g1, g3])
        l7.generos.append(g1)
        
        l8.generos.extend([g1, g3])
        l9.generos.extend([g1, g3])
        
        l10.generos.extend([g2, g4])
        l11.generos.extend([g3, g4])

        db.session.add_all([a1, a2, a3, a4, a5])
        db.session.add_all([g1, g2, g3, g4, g5, g6])
        db.session.add_all([l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11])
        
        db.session.commit()
        print("Base de datos llenada exitosamente ")

def consultar_datos():
    with app.app_context():
        print("\nOBTENER LIBROS DE LSO AUTORES")

        autores = Autor.query.all()
        for autor in autores:
            print("\nAUTOR:")
            print(autor)
            print("\nLIBROS")
            for libro in autor.libros:
                print(libro)
        print("==========================LISTADO DE LIBROS Y GENEROS=======================")
        libros = Libro.query.all()
        for l in libros:
            print(f"{l.titulo} tiene el genero de:")
            for g in l.generos:
                print(f"\n - {g.nombre_genero}")
        print("==========================LISTADO DE GENEROS CON SUS LIBROS=======================")
        generos = Genero.query.all()
        for g in generos:
            print(f"Los libros de genero '{g.nombre_genero}' son: ")
            for l in g.libros:
                print(f"\n - {l.titulo}")
        
def actualizar_datos():
    with app.app_context():
        print("============================ACTUALIZANDO EL TITULO DE UN LIBRO=================")
        print("TITULO DE LIBRO: SANGRE DE MESTIZOS, RENOMBRANDO A SANGRE DE MESTIZOS EDICION 2")
        libro = Libro.query.filter_by(id=1).first()  #LIBRO SANGRE DE MESTIZOS
        if libro:
            libro.titulo = "SANGRE DE MESTIZOS Edición 2"
            db.session.commit()
            print("\nLIBRO ACTUALIZADO EXITOSAMENTE")
        else:
            print("\nNO SE ENCONTRO EL LIBRO")

def eliminar_datos():
    with app.app_context():
        print("\n=======================ELIMINACION DE UN AUTOR CON SUS LIBROS============================")
        print("\nAutor: Marian Rojas Estapé")
        autor = Autor.query.filter_by(id=2).first()
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("\nAUTOR ELIMINADO")
        else:
            print("\nAUTOR NO ENCONTRADO")
if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    consultar_datos()
    eliminar_datos()
    consultar_datos()