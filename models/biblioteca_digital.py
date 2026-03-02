class BibliotecaDigital:
    def __init__(self):
        self.__recursos = []
    
    def añadir_recurso(self, recurso):
        self.__recursos.append(recurso)
    
    def listar_recursos(self):
        if not self.__recursos:
            print("No hay recursos cargados.")
            return

        for recurso in self.__recursos:
            print(f"{recurso.tipo()} - {recurso.descripcion_basica()}")
    
    def abrir_todos(self):
        for recurso in self.__recursos:
            recurso.abrir()

    def obtener_recursos(self):
        return list(self.__recursos)
