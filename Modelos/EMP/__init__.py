from database import Base
from mdEnums import TipoHorarioEnum, TipoFichadaEnum, EstadoAsistenciaEnum

from mdTiendas import Tienda
from mdPuestos import Puesto
from mdAtributos import Atributo
from mdTurnoMaestro import TurnoMaestro
from mdEmpleados import Empleado
from mdHorarios import Horario
from mdTicketEmpleado import TicketsEmpleado
from mdFichada import Fichadas
from mdAsistencia import Asistencias

# Declaramos __all__ para que al hacer `from Modelos.EMP import *` o referenciarlo, esté todo expuesto.
__all__ = [
    "Base",
    "Tienda",
    "Puesto",
    "Atributo",
    "TurnoMaestro",
    "Empleado",
    "Horario",
    "TicketsEmpleado",
    "Fichadas",
    "Asistencias"
]