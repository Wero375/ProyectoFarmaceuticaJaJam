from exceptions.custom_exceptions import LoteInvalidoError

class LoteService:
    def __init__(self, repository):
        self.repository = repository

    def registrar_lote(self, lote):
        if lote.tamaño_lote <= 0:
            raise LoteInvalidoError("El tamaño del lote debe ser mayor a cero para poder registrarlo.")

        self.repository.crear_lote(
            lote.nombre_producto, 
            lote.forma_farmaceutica, 
            lote.numero_lote, 
            lote.tamaño_lote, 
            lote.estado_calidad
        )

    def actualizar_estado(self, id_lote, nuevo_estado):
        estados_validos = ["Aprobado", "Cuarentena", "Rechazado"]
        if nuevo_estado not in estados_validos:
            raise LoteInvalidoError("Estado de calidad no válido.")
            self.repository.actualizar_lote(id_lote, nuevo_estado)

    def eliminar_lote(self, id_lote):
        self.repository.eliminar_lote(id_lote)

    def obtener_todos(self):
        return self.repository.ver_lotes()

    def actualizar_lote(self, id_lote, nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad):
        if tamaño_lote <= 0:
            raise LoteInvalidoError("El tamaño del lote debe ser mayor a cero para poder actualizarlo.")
        self.repository.actualizar_lote(id_lote, nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad)

    def exportar_lotes_a_json(self, lista_lotes, nombre_archivo="lotes_respaldo.json"):
        from utils.file_manager import exportar_lotes_a_json
        exportar_lotes_a_json(lista_lotes, nombre_archivo)

    def exportar_lotes_a_csv(self, lista_lotes, nombre_archivo="lotes_respaldo.csv"):
        from utils.file_manager import exportar_lotes_a_csv
        exportar_lotes_a_csv(lista_lotes, nombre_archivo)