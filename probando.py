print("""\n"Me pegué una engoradada la hijueputa 
y no quiero seguir así."\n
            Luis Miguel Núñes. 2025.\n\n""")

class alimento:
    def __init__(self,calorias,proteinas,grasas,hidratos):
        self.calorias = calorias
        self.proteinas = proteinas
        self.grasas = grasas
        self.hidratos = hidratos
        
    def macros(self):
        return f'INFORMACIÓN DE ALIMENTO:\nCALORIAS:    {self.calorias}\nPROTEINAS: {self.proteinas}\n GRASAS:    {self.grasas}\n HIDRATOS:  {self.hidratos}\n'
        
