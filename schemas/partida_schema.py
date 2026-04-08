from pydantic import BaseModel
from typing import Optional

class Partida(BaseModel):
    adversario: str
    local: str
    sets_vencidos: int
    sets_perdidos: int
    pontos_bloqueio: int
    pontos_saque: int    
    pontos_ataque: int   
    defesas: int         


class UpdatePartida(BaseModel):
    adversario: Optional[str] = None
    local: Optional[str] = None
    sets_vencidos: Optional[int] = None
    sets_perdidos: Optional[int] = None  
    pontos_bloqueio: Optional[int] = None
    pontos_saque: Optional[int] = None
    pontos_ataque: Optional[int] = None
    defesas: Optional[int] = None