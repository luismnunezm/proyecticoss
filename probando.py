print("""\n"Me pegué una engoradada la hijueputa 
y no quiero seguir así."\n
            Luis Miguel Núñes. 2025.\n\n""")

class alimento:
    def __init__(self,nombre,gramos):
        self.nombre = nombre
        self.gramos = gramos

        
    def macros(self):
        return f'Has tomado {self.gramos} de {self.nombre}'
    
alimento1= alimento(
    input('Qué alimento has tomado?:'),
    int(input('Cuántos gramos?:'))
)

#cambios hasta aqui


   
        
