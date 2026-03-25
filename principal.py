from formulario import Formulario
#*** zona de codigo principal ****
obj_formulario = Formulario() # creo una instancia  
aux_formulario = obj_formulario.iniciar_ventana()
obj_formulario.iniciar_preguntas() #retorno

# linea 8 es traer ventana...
aux_formulario.mainloop() # siempre ir al final