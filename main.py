""" ======================= CABECERA ======================== 
Nombre del proceso: Calculadora - Proyecto práctico
Nombre del robot: Calculadora
Autor: Fredy Trejos  
Fecha de creación: 09/09/2024
Descripción de bot: Realizar calculadora con operaciones básicas
Autor de la última modificación: Fredy Trejos
Fecha última modificación: 10/09/2024
Descripción de la última modificación: Aplicar modificaciones según daily 10/09 
"""

from tkinter import Tk
from interfaz import InterfazCalculadora

if __name__ == "__main__":
    root = Tk()
    app = InterfazCalculadora(root)
    root.mainloop()

