from fastapi import FastAPI, Body, Path, Query #en el query le decimos al id que no viene del query sino de un parametro del body

app= FastAPI()

app.title = "Practico" 

jugadores_goleadores = [
    {
        "id": 1,
        "nombre": "Lionel Messi",
        "goles": 901
    },
    {
        "id": 2,
        "nombre": "Cristiano Ronaldo",
        "goles": 969
    },
    {
        "id": 3,
        "nombre": "Pele",
        "goles": 778
    }
]       

@app.get("/jugadores")
async def get_jugadores():
    return jugadores_goleadores

@app.get("/jugadores/{id}")
async def get_jugador(id:int = Path (gt=0)):
    for jugador in jugadores_goleadores:
        if jugador ["id"] == id:
            return jugador
    return {"error": "Jugador no encontrado"}     

@app.post("/jugadores")
async def agregar_goleador(id:int,nombre:str = Body(min_length=4, max_length=100),goles:int = Body(min_digits=0)):
    nuevo_jugador = {
        "id" : id,
        "nombre" : nombre,
        "goles" : goles
    }
    jugadores_goleadores.append(nuevo_jugador)
    return nuevo_jugador

@app.put("/jugadores/{goles}")
async def actualizar_goles(id:int, goles:int):
    for jugador in jugadores_goleadores:
        if jugador ["id"] == id:
            jugador ["goles"] = goles
            return jugador
    return {"error": "detail" "not found"}

@app.delete("/jugadores/{id}")
async def eliminar_jugador(id:int, reiniciar:bool = Query(default=False, description="Indica si se debe eliminar el jugador o no")):
    for jugador in jugadores_goleadores:
        if jugador ["id"] == id:
            if reiniciar:
                jugador ["goles"] = 0
            else:
                jugadores_goleadores.remove(jugador)
            return {"message": "Jugador eliminado o rerseteado correctamente"}