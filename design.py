from tkinter import ttk

def configurar_estilos():
    """
    Configura los estilos para los widgets de la interfaz.
    """
    estilos = ttk.Style()
    estilos.configure('mainframe.TFrame', background="#DBDBDB")
    estilos.theme_use('clam')

    estilos.configure('Label1.TLabel', font="arial 18")
    estilos.configure('Label2.TLabel', font="arial 28")

    estilos.configure('Btn_Num.TButton', font='arial 22', width=5, background="#FFFFFF", relief="flat")
    estilos.map('Btn_Num.TButton', foreground=[('active', '#FFFFFF')], background=[('active', '#858585')])

    estilos.configure('Btn_Del.TButton', font='arial 22', width=5, background="#CECECE", relief="flat")
    estilos.map('Btn_Del.TButton', foreground=[('active', '#FF0000')], background=[('active', '#858585')])

    estilos.configure('Btn_Restantes.TButton', font='arial 22', width=5, background="#CECECE", relief="flat")
    estilos.map('Btn_Restantes.TButton', foreground=[('active', '#FFFFFF')], background=[('active', '#858585')])
