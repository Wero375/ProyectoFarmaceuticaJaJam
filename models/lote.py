from dataclasses import dataclass

@dataclass
class lote:
    id: int
    nombre_producto: str
    forma_farmaceutica: str
    numero_lote: str
    tamaño_lote: int
    estado_calidad: str