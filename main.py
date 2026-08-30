import sys
import os

# Agrega la carpeta raíz del proyecto al sistema de rutas de Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from repositories import CRUD  # Importas todo el archivo CRUD
from services.lote_service import LoteService
from exceptions.custom_exceptions import LoteInvalidoError
from models.lote import lote

def main():
    service = LoteService(CRUD)

    while True:
        print("\n--- MENÚ GESTIÓN DE LOTES ---")
        print("1. Ver lotes")
        print("2. Registrar nuevo lote")
        print("3. Actualizar lote")
        print("4. Eliminar lote")
        print("5. Actualizar estado de lote")
        print("6. Exportar lotes a JSON o CSV")
        print("7. Salir")
        
        opcion = input("Elige una opción: ")

        if opcion == "1":
            print("\n--- LISTA DE LOTES ---")
            lotes = service.obtener_todos() 
            for l in lotes:
                print(l)

        elif opcion == "2":
            print("\n--- REGISTRAR LOTE ---")
            nombre = input("Nombre del producto: ")
            forma = input("Forma farmacéutica: ")
            num_lote = input("Número de lote: ")
            
            try:
                tamano = float(input("Tamaño del lote: "))
                estado = input("Estado de calidad: ")

                # Creamos el objeto con la Dataclass
                nuevo_lote = lote(id=0, nombre_producto=nombre, forma_farmaceutica=forma, 
                                  numero_lote=num_lote, tamaño_lote=tamano, estado_calidad=estado)
                service.registrar_lote(nuevo_lote)
                print("¡Lote registrado con éxito!")

            except LoteInvalidoError as e:
                print(f"\n[Error de negocio]: {e}")
            except ValueError:
                print("\n[Error]: Ingresa un valor numérico válido para el tamaño.")

        elif opcion == "3":
            lote_id = input("Ingresa el ID del lote a actualizar: ")
            nombre = input("Nuevo nombre del producto: ")
            forma = input("Nueva forma farmacéutica: ")
            num_lote = input("Nuevo número de lote: ")
            
            try:
                tamano = float(input("Nuevo tamaño del lote: "))
                estado = input("Nuevo estado de calidad: ")
                
                # Pasamos el lote_id y los datos nuevos
                service.actualizar_lote(lote_id, nombre, forma, num_lote, tamano, estado)
                print("¡Lote actualizado con éxito!")
                
            except LoteInvalidoError as e:
                print(f"\n[Error de negocio]: {e}")
            except ValueError:
                print("\n[Error]: Ingresa un valor numérico válido para el tamaño.")
        elif opcion == "4":
            lote_id = input("Ingresa el ID del lote a eliminar: ")
            service.eliminar_lote(lote_id)
            print("¡Lote eliminado con éxito!")

        elif opcion == "5":
            lote_id = input("Ingresa el ID del lote a actualizar: ")
            estado_nuevo = input("Ingresa el nuevo estado de calidad: ")
            try:
                service.actualizar_estado(lote_id, estado_nuevo)
                print("¡Estado del lote actualizado con éxito!")
            except LoteInvalidoError as e:
                print(f"\n[Error de negocio]: {e}")
            except ValueError:
                print("\n[Error]: Ingresa un valor válido para el estado .")
        elif opcion == "6":
            print("\n--- FORMATO DE RESPALDO ---")
            print("1. Exportar a JSON")
            print("2. Exportar a CSV")
            sub_opcion = input("Elige el formato (1 o 2): ")
            
            try:
                # Primero obtenemos todos los lotes de la base de datos
                lotes = service.obtener_todos()
                
                if sub_opcion == "1":
                    service.exportar_lotes_a_json(lotes)
                    print("¡Respaldo en JSON generado con éxito!")
                elif sub_opcion == "2":
                    service.exportar_lotes_a_csv(lotes)
                    print("¡Respaldo en CSV generado con éxito!")
                else:
                    print("\n[Aviso]: Opción de formato no válida. No se generó ningún archivo.")
                    
            except Exception as e:
                print(f"\n[Error al exportar]: {e}")
              
        elif opcion == "7":
            print("¡Saliendo del sistema. Adiós!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()