#Solucion a la division con cero
try:
   comida = float(input("Ingrese monto total comida: "))
   bebida_sa = float(input("Ingrese monto total bebida sin alcohol: "))
   bebida_ca = float(input("Ingrese monto total bebida con alcohol: "))
   invitados = int(input("Ingrese la cantidad de invitados: "))
   invitados_ca = int(input("Ingrese la cantidad de invitados que consumen alcohol: "))

   importe = comida/invitados + bebida_sa / invitados
   try:
        extra = bebida_ca/invitados_ca
   except ZeroDivisionError:
     extra = 0
     print("No hay personas que toman alchol.") 
   else:         
     print("El importe extra por el consumo de alchol es de: $ ",extra)
   
     print("El importe que debe abonar cada invitado es de: $", importe)
except ValueError: 
   print("Los datos ingresados son erroneos."
         "n\Por favor vuelva a intentarlo solo con valores numéricos.") 