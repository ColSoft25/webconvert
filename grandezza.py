from dataclasses import dataclass
from unita import Unità
@dataclass
class Grandezza:
    nome:str
    unita_standard: str
    lista_unita: list[Unità]
