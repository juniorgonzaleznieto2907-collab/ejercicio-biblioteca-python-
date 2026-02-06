class Api_lista_autores:
    def _init_(self):
        self.Api_lista_autores = []
        
    def agregar_autores(self, nuevo_autor):
        datos_nuevos = [nuevo_autor.get_nombre(), nuevo_autor.get_fecha()]
        self.Api_lista_autores.append(datos_nuevos)
        
    def mostrar_lista_autores(self):
        print(self.Api_lista_autores)
        
        for i in range (len (self.Api_lista_autores)):
            print ("imprimir por poscicion ")
            print (self.Api_lista_autores[i])
            
            for i in range (len (self.Api_lista_autores [i]) ):
                print ("imprimir por poscicion de las hijas ")
                print (self.Api_lista_autores [i] [i] )
                
            