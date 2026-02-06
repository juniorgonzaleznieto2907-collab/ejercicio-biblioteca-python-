from Libro_modelo import Libro_modelo
from autor_modelo import Autor_modelo
from Libro_bd import base_datos_libro

obj_bd = base_datos_libro()

obj_autor = Autor_modelo("violencia", "Meilin Gabriela","18", "2008","Colombiana" )
lista_datos_autor=["Gabriela","Ortega", "08/04/2008", "Argentina" ]
lista_datos_autor1=["Thomas", "Blanco", "22/02/2007", "Colombiano" ]


obj_libro1 = Libro_modelo("2012-09-21", 430, "Aventura", "Ficción")
obj_libro2 = Libro_modelo("2023-12-25", 150, "Ciencia", "No Ficción")
obj_libro3 = Libro_modelo("2022-07-29", 270, "Historia", "Ficción")

obj_bd.guardar_libro(obj_libro1)
obj_bd.guardar_libro(obj_libro2)
obj_bd.guardar_libro(obj_libro3)



obj_bd.remover_libros(obj_libro1)
obj_bd.mostrar_info()