import enum

class TipoHorarioEnum(str, enum.Enum):
    Maestro = "Maestro"
    Manual = "Manual"

class TipoFichadaEnum(str, enum.Enum):
    Entrada = "Entrada"
    Salida = "Salida"

class EstadoAsistenciaEnum(str, enum.Enum):
    OK = "OK"
    Tarde = "Tarde"
    Ausente = "Ausente"
    SinSalida = "Sin Salida"