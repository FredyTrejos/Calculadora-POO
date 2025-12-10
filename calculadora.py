import json

class Calculadora:
    def __init__(self):
        # Cargar el archivo config.json
        try:
            with open('config/config.json', 'r') as f:
                config = json.load(f)
        except FileNotFoundError:
            print("Error: El archivo 'config.json' no se encontró.")
        except json.JSONDecodeError:
            print("Error: El archivo 'config.json' tiene un formato incorrecto.")
        
        # Asignar variables desde el archivo JSON
        self.operaciones = config.get('operaciones', [])
        self.num = config.get('num', [])    


    def ingresar_valores(self, tecla, entrada1, entrada2):
        """
        Recibe los valores de los botones, llenará ambas entradas y evaluará el resultado.
        Args:
        - tecla: botón que fue presionado, traerá su valor de la función lambda.
        - entrada#: valores de las entradas en la calculadora
        """
        try:
            if tecla.isdigit():
                # Si la tecla es un dígito, se agrega a entrada2
                if entrada1.get() and entrada1.get()[-1] in self.num:
                    entrada1.set('')
                    entrada2.set(tecla)
                else:    
                    entrada2.set(entrada2.get() + tecla)

            # ==========================================

            elif tecla in self.operaciones and len(entrada2.get()) > 0:
                entrada2.set(entrada2.get() + tecla)
                
                if entrada1.get() == '' or entrada1.get()[-1] in self.operaciones:
                    entrada1.set(entrada1.get() + entrada2.get())
                    entrada2.set('')

            elif tecla in self.operaciones and len(entrada1.get()) > 0:
                if entrada1.get()[-1] in self.operaciones:
                    entrada2.set(tecla)
                    nuevo_valor = entrada1.get()[:-1] + entrada2.get()
                    entrada1.set(nuevo_valor)
                    entrada2.set('')
                else:
                    entrada2.set(entrada2.get() + tecla)
                    entrada1.set(entrada1.get() + entrada2.get())
                    entrada2.set('')
        
        except ValueError as e:
            # Captura errores relacionados con valores inválidos (por ejemplo, si eval se usa incorrectamente)
            entrada1.set('Error: Valor no válido')
            entrada2.set('')
            print(f"Error de valor: {e}")
        
        except Exception as e:
            # Captura cualquier otro error inesperado
            entrada1.set(f"Error inesperado: {e}")
            entrada2.set('')
            print(f"Ha ocurrido un error inesperado: {e}")          


    def resultado(self, resultado, entrada1, entrada2):
        """
        imprimirá el resultado, recibe ambas entradas y devuelve el resultado
        Evalua si lo de la entrada1 es una operación matemática y arroja el resultado 
        Args:
        - entrada#: valores que recibe
        - resultado: resultado quedará en la entrada2 
        """
        try:
            if entrada1.get() and entrada1.get()[-1] in self.operaciones and entrada2.get() and entrada2.get()[0] in self.num and entrada1.get() > '0':
                entrada1.set(entrada1.get() + entrada2.get())
                if entrada1.get() and entrada1.get()[-1] in self.num:

                    # Intentar evaluar la expresión en entrada1
                    resultado = eval(entrada1.get())
                    entrada1.set(resultado)
                    entrada2.set('')                    
                    
                    
                else:
                    raise Exception()
                
            elif entrada1.get() and entrada1.get()[-1] in self.operaciones:
                raise Exception('Syntax Error')      
            else:
                raise Exception("Syntax Error")
            
                

        except SyntaxError:
            self.DivisionCero(entrada1, entrada2)

        except Exception:            
            self.DivisionCero(entrada1, entrada2)



    def DivisionCero(self, entrada1, entrada2):
        """
        Recibe las entradas para comprobar si en la entrada 1 existe "/0" (división por cero), dejar un mensaje y limpiar la entrada 2
        Args:
        - entrada1: valor a comprobar
        - entrada2: limpiar 
        """
        try:
            # Verifica si entrada1 contiene la operación división y se intenta dividir entre 0
            if entrada1.get() and '/0' in entrada1.get():
                # Aquí podrías capturar y manejar el error antes de que ocurra
                raise ZeroDivisionError("No se puede dividir entre cero.")
        except ZeroDivisionError as e:
            # Manejar la excepción: mostrar el mensaje de error y limpiar entrada2
            entrada1.set('Error: ' + str(e))
            entrada2.set('')  # Limpia entrada2 después de capturar el error

    def valores_teclado(self, event, entrada1, entrada2):
        """
        Recibe el evento de los valores por teclado.
        Args:
        - event: será igual a tecla (event.char) 
        """
        try:
            tecla = event.char
            
            #print(event)
            
            self.ingresar_valores(tecla, entrada1, entrada2)
    
        except AttributeError as e:
            print(f"Error de atributo: {e}")
        except ValueError as e:
            print(f"Error de valor: {e}")
        except Exception as e:
            print(f"Ha ocurrido un error inesperado: {e}")
