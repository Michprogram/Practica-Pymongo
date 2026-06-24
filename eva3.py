import time, json
from pymongo import MongoClient

servidor = MongoClient["mongodb://127.0.0.1:127017/"]
db= servidor[datos]
col1 = [ttt]
col2 = [vvv]


validar_menu(option)
  opciones_validas = ["1", "2", "0"]
  if option not in opciones_validas:
    print("Ingrese una opcion valida")
    time.sleep(1)
  else:
    print()

#Cargar Json
if col1.count_documents({}) == 0:
    with open("t.json", "r", encoding = "utf-8") as archivo:
    datos_t = json.load(archivo)
    col1.insert_many(datos_t)
    print("Datos JSON importados")


def mostrar_ttt()
  datos = col1.find()
  for dato in datos:
    print(f"Dato: [{dato['codigo']}]")


def mostrar_vvv()
  datos = col2.find()
  for dato in datos:
  print(f"Dato: [{dato['codigo']}]")


while True:
  print("-----menu-----")
  print("1. Mostrar ttt")
  print("2. Mostrar vvv")
  print("0. Salir")
  
  
  option = input("ingrese una opcion:" )
  validar_menu(option)
  if option == "1":
    mostrar_ttt()
  if option == "0":
    print("Saliendo...")
    break 
    
    
    
  
