from database import partidas_collection
from bson import ObjectId

def create_partida(partida_dict):
    return partidas_collection.insert_one(partida_dict)

def get_all_partidas():
    return list(partidas_collection.find())

def get_partida_by_id(partida_id):
    return partidas_collection.find_one({"_id": ObjectId(partida_id)})

def update_partida(partida_id, partida_dict):
    return partidas_collection.update_one(
        {"_id": ObjectId(partida_id)},
        {"$set": partida_dict}
    )

def delete_partida(partida_id):
    return partidas_collection.delete_one(
        {"_id": ObjectId(partida_id)}
    )