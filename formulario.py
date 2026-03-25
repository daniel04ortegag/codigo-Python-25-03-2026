import tkinter as Ventana # "Ventana " es el sobre nombre asignado a 

class Formulario:
    def __init__(self):
        self.colorRojo = "red"
        self.colorAmarillo = "yellow"
        self.entry_nombre = ""
        self.label_resultado = ""
        self.formulario = ""
    
    def iniciar_ventana(self):
       self.formulario = Ventana.Tk() # crea la ventana
       self.formulario.title("registro de Cliente.") # crea el titulo de la ventana 
       self.formulario.geometry("700x300") # s
       self.formulario.resizable(False, False) #
       self.formulario.configure(bg= "red", cursor= "hand2")
       return self.formulario
    
    def iniciar_preguntas(self):
        # se crea los label de las preguntas
        labelNombre = Ventana.Label(self.formulario,text="digite el nombre del cliente")
        labelNombre. configure(padx=10, pady=10, anchor="w", borderwidth=2, fg="blue")
        labelNombre.pack()

#entry ---> input text --> cajitas de texto
        self.entry_nombre = Ventana.Entry(self.formulario)
        self.entry_nombre.configure(bg="yellow")
        self.entry_nombre.pack()

        # button --> boton
        boton_enviar = Ventana.Button(self.formulario, text="enviar", font=("Arial",16, "bold"), command=self.hacer_clic )
        boton_enviar.configure(bg="orange", fg=self.colorAmarillo, width=30)
        boton_enviar.pack()

    def hacer_clic(self):
        print("click...")

    def tomar_datos(self):
        aux_dato = self.entry_nombre.get()
        self.imprimir_datos(aux_dato)

    def imprimir_datos(self, aux_dato):
        labelResultado = Ventana.Label(self.formulario, text = aux_dato)      
        labelResultado.configure(bg= self.colorAmarillo)
        labelResultado.pack(padx=10, pady=12)


         
    
    
  
   
 
    
