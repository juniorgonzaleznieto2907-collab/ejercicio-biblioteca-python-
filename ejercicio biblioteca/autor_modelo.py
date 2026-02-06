class Autor_modelo:
    def __init__(self, dato_nombre, dato_fecha):
        self.nombre = dato_nombre
        self.fecha = dato_fecha


    def registrar_datos(self):
        mensaje = " se registraron los datos"
        return mensaje

    def buscar_autor(self, dato_buscar):
        mensaje = "autor existe en la base de datos" + dato_buscar
        return mensaje

    def dar_baja_autor(self, dato):
        mensaje = "el autor esta inactivo" + dato
        return mensaje

    def ver_info(self):
        print(f"nombre: {self.nombre} - fecha: {self.fecha}")