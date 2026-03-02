from .recurso_digital import RecursoDigital

class Podcast(RecursoDigital):
    def __init__(self, titulo, autor, anio, num_episodios, tema):
        super().__init__(titulo, autor, anio)
        self.num_episodios = num_episodios
        self.tema = tema
    
    def abrir(self):
        print(f"Reproduciendo podcast '{self.get_titulo()}' sobre {self.tema}")
    
    def tipo(self):
        return "Podcast"
