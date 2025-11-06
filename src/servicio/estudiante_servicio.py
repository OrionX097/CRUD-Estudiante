from modelo.estudiante import Estudiante
from basedato.conexion import db

class EstudianteServicio:
    @staticmethod
    def crear_tabla():
        db.connect()
        db.create_tables([Estudiante], safe=True)
        db.close


    @staticmethod
    def crear(nombre,apellido,dni,fechanac):
        estudiante=Estudiante.create(nombre=nombre,apellido=apellido,dni=dni,fechanac=fechanac)
        return estudiante
    
    @staticmethod
    def listar():
        return list(Estudiante.select())
    
    @staticmethod
    def eliminar(id_estudiante):
        try:
            estudiante = Estudiante.get_by_id(id_estudiante)
            estudiante.delete_instance()
            return True
        except Estudiante.DoesNotExist:
            return False
    
    @staticmethod
    def actualizar(id_estudiante, nombre=None, apellido=None,dni=None,fechanac=None):
        try:
            estudiante = Estudiante.get_by_id(id_estudiante)
            if not estudiante:
                return None

            if nombre:
                estudiante.nombre = nombre
            if apellido:
                estudiante.apellido = apellido
            if dni:
                estudiante.dni = dni
            if fechanac:
                estudiante.fechanac = fechanac

            estudiante.save()
            return True
        except Estudiante.DoesNotExist:
            return False
        
    @staticmethod
    def eliminar(id_estudiante):
        try:
            estudiante = Estudiante.get_by_id(id_estudiante)
            estudiante.delete_instance()
            return True
        except Estudiante.DoesNotExist:
            return False