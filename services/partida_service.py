from repositories.partida_repository import *
from bson import ObjectId

def format_partida(partida):
    return {
        "id": str(partida["_id"]),
        "adversario": partida["adversario"],
        "local": partida["local"],
        "sets_vencidos": partida["sets_vencidos"],
        "sets_perdidos": partida.get("sets_perdidos", 0), 
        "pontos_bloqueio": partida["pontos_bloqueio"],
        "pontos_saque": partida["pontos_saque"],
        "pontos_ataque": partida["pontos_ataque"],
        "defesas": partida["defesas"]
    }

def create_partida_service(partida):
    result = create_partida(partida.model_dump())
    return {"message": "Partida criada", "id": str(result.inserted_id)}

def get_all_partidas_service():
    partidas = get_all_partidas()
    return [format_partida(partida) for partida in partidas]

def get_partida_by_id_service(partida_id):
    try:
        partida = get_partida_by_id(partida_id)
    except:
        return {"error": "ID Inválido"}
    if not partida:
        return {"error": "Partida não encontrada"}
    return format_partida(partida)

def update_partida_service(partida_id, partida):
    try:
        result = update_partida(partida_id, partida.model_dump())
    except:
        return {"error": "ID Inválido"}
    if result.matched_count == 0:
        return {"error": "Partida não encontrada"}
    return {"message": "Partida atualizada"}

def update_partida_service(partida_id, partida_data):
    
    update_data = {k: v for k, v in partida_data.model_dump().items() if v is not None}
    
    try:
        if len(update_data) >= 1:
            result = update_partida(partida_id, update_data)
        else:
            return {"message": "Nenhum campo para atualizar"}
            
    except:
        return {"error": "ID Inválido"}
        
    if result.matched_count == 0:
        return {"error": "Partida não encontrada"}
        
    return {"message": "Partida atualizada com sucesso"}

def delete_partida_service(partida_id):
    try:
        result = delete_partida(partida_id)
    except:
        return {"error": "ID Inválido"}
    if result.deleted_count == 0:
        return {"error": "Partida não encontrada"}
    return {"message": "Partida deletada"}