import json
import csv

def exportar_lotes_a_json(lista_lotes, nombre_archivo="lotes_respaldo.json"):
    # Convertimos los objetos a diccionarios para que Python los pueda escribir en el archivo
    datos = [l.__dict__ for l in lista_lotes]
    
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=4)
    print(f"¡Datos exportados exitosamente a {nombre_archivo}!")

def exportar_lotes_a_csv(lista_lotes, nombre_archivo="lotes_respaldo.csv"):
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Nombre", "Forma Farmacéutica", "Número Lote", "Tamaño", "Estado"])
        for l in lista_lotes:
            writer.writerow([l.id, l.nombre_producto, l.forma_farmaceutica, l.numero_lote, l.tamano_lote, l.estado_calidad])
    print(f"¡Datos exportados exitosamente a {nombre_archivo}!")