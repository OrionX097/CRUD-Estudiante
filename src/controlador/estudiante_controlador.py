from servicio.estudiante_servicio import EstudianteServicio

class EstudianteControlador:
    def crear(nombre,apellido,dni,fechanac):
        return EstudianteServicio.crear(nombre,apellido,dni,fechanac)

    def listar():
        return EstudianteServicio.listar()
    
    def actualizar(id_estudiante,nombre=None, apellido= None,fechanac=None,dni=None):
        return EstudianteServicio.actualizar(id_estudiante ,nombre,apellido,dni,fechanac)

    def eliminar(id_estudiante):
        return EstudianteServicio.eliminar(id_estudiante)
    
    