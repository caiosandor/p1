from fastapi import APIRouter
from schemas.partida_schema import Partida  
from services.partida_service import *
from schemas.partida_schema import Partida, UpdatePartida

router = APIRouter()

#GET/All partidas
@router.get("/partidas")
def list_partidas():
    return get_all_partidas_service()

#POST - CREATE PARTIDA
@router.post("/partidas")
def create_partida(partida: Partida):
    return create_partida_service(partida)
    
#GET - PARTIDA BY ID
@router.get("/partidas/{partida_id}")
def get_partida(partida_id: str):
    return get_partida_by_id_service(partida_id)

#UPDATE
@router.put("/partidas/{partida_id}")
def update_partida(partida_id: str, partida: UpdatePartida): 
    return update_partida_service(partida_id, partida)

#DELETE
@router.delete("/partidas/{partida_id}")
def delete_partida(partida_id: str):
    return delete_partida_service(partida_id)