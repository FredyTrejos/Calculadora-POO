from tkinter import *  # noqa: F403
from tkinter import ttk
from calculadora import Calculadora
from design import configurar_estilos  # Importamos los estilos desde config_ui

class InterfazCalculadora:
    def __init__(self, root):
        """
        Inicializa la interfaz de la calculadora.
        """
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("+500+80")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.calculadora = Calculadora()
        self.entrada1 = StringVar()  # noqa: F405
        self.entrada2 = StringVar()  # noqa: F405

        configurar_estilos()
        self.setup_ui()


    def setup_ui(self):
        """
        Configura la interfaz con botones y etiquetas.
        """
        mainframe = self.crear_mainframe(self.root)
        self.crear_labels(mainframe)
        self.crear_botones(mainframe)
        for child in mainframe.winfo_children():
            child.grid_configure(ipady=10, padx=1, pady=1)

        self.root.bind('<Key>', self.valores_teclado)
        self.root.bind('<BackSpace>', self.limpiar)
        self.root.bind('<Return>', self.resultado)


    def crear_mainframe(self, root):
        """
        Crea el marco principal de la interfaz.
        """
        mainframe = ttk.Frame(root, style="mainframe.TFrame")
        mainframe.grid(column=0, row=0, sticky=(W, N, E, S))  # noqa: F405
        for i in range(4):
            mainframe.columnconfigure(i, weight=1)
        for i in range(6):
            mainframe.rowconfigure(i, weight=1)

        return mainframe


    def crear_labels(self, frame):
        """
        Crea las etiquetas de la interfaz.
        """
        lblEntrada1 = ttk.Label(frame, textvariable=self.entrada1, style="Label1.TLabel", anchor="e")
        lblEntrada1.grid(column=0, row=0, columnspan=4, sticky=(W, N, E, S))  # noqa: F405

        lblEntrada2 = ttk.Label(frame, textvariable=self.entrada2, style='Label2.TLabel', anchor="e")
        lblEntrada2.grid(column=0, row=1, columnspan=4, sticky=(W, N, E, S))  # noqa: F405


    def crear_botones(self, frame):
        """
        Crea los botones numéricos y de operaciones.
        """
        botones = [
            ('7', 0, 2), ('8', 1, 2), ('9', 2, 2),
            ('4', 0, 3), ('5', 1, 3), ('6', 2, 3),
            ('1', 0, 4), ('2', 1, 4), ('3', 2, 4),
            ('0', 0, 5)
        ]

        for (text, col, row) in botones:
            self.crear_boton(frame, text, col, row, "Btn_Num.TButton")

        self.crear_boton(frame, "C", 3, 2, "Btn_Del.TButton", self.limpiar)
        self.crear_boton(frame, "=", 3, 3, "Btn_Restantes.TButton", self.resultado)
        self.crear_boton(frame, "+", 3, 4, "Btn_Restantes.TButton", lambda: self.calculadora.ingresar_valores('+', self.entrada1, self.entrada2))
        self.crear_boton(frame, "-", 3, 5, "Btn_Restantes.TButton", lambda: self.calculadora.ingresar_valores('-', self.entrada1, self.entrada2))
        self.crear_boton(frame, "x", 2, 5, "Btn_Restantes.TButton", lambda: self.calculadora.ingresar_valores('*', self.entrada1, self.entrada2))
        self.crear_boton(frame, chr(247), 1, 5, "Btn_Restantes.TButton", lambda: self.calculadora.ingresar_valores('/', self.entrada1, self.entrada2))


    def crear_boton(self, frame, text, col, row, style, command=None):
        """
        Crea un botón con el texto, columna, fila y estilo indicados.
        """
        btn = ttk.Button(frame, text=text, style=style, command=command or (lambda t=text: self.calculadora.ingresar_valores(t, self.entrada1, self.entrada2)))
        btn.grid(column=col, row=row, sticky=(W, N, E, S))  # noqa: F405


    def limpiar(self, *args):
        self.entrada1.set('')
        self.entrada2.set('')

    def resultado(self, event=None):
        self.calculadora.resultado(event, self.entrada1, self.entrada2)

    def valores_teclado(self, event):
        self.calculadora.valores_teclado(event, self.entrada1, self.entrada2)
