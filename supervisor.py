#esta clase hace lo siguiente:

import os

class Supervisor:
    def __init__(self):
        self.data = {}
    
    #fonction que permite limpiar la pantalla
    def clear_screen(self):
        os.system("cls")
    
    #fonction que permite mostrar un mensaje de despedida