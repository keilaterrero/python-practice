#aprendiendoprogdia1
#ejercicio1 programa que pregunte nombre, edad y profesion
name = input("whats your name?")
age = int(input("whats your age?"))
profession = input("whats your profession?")
print("Hi",name,"Nice to meet you")

#ejercicio2 ver si esa persona puede acceder a un servivio segun su edad 
servicio = input("a que servivio web de programacion quieres entrar?")
if age>=18:
 print("Bienvenido el servivio" ,servicio, " estadisponible para ti")
else:
  print("Lo siento no tienes suficiente edad")

#ejercicio3 imprimir numero de 1-20 y mostrar cuales son pares 
for num in range(1,21):
  if num % 2 == 0:
   print("El numero ",num,"es par")
else:
   print(num) 

#ejercicio 4 
herramientas_IA = ["herramientas IA: ChatGPT", "Geminis", "Deepseek", "Copilot"]
for heramientas in herramientas_IA:
  print(heramientas)
   
