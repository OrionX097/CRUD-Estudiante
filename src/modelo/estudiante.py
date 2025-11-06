from peewee import *
from basedato.conexion import db

class Estudiante(Model):
    nombre=CharField()
    apellido=CharField()
    dni=IntegerField()
    fechanac=CharField()

    class Meta:
        database = db
        table_name = "estudiante"