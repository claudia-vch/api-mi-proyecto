from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API Mi Proyecto", version="1.0.0", description="API REST de tareas para el Reto Integrador 10.7")

class TareaEntrada(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    descripcion: str = Field(default="", max_length=500)
    completada: bool = False

class Tarea(TareaEntrada):
    id: int

_tareas: dict[int, Tarea] = {}
_siguiente_id = 1

@app.get("/", tags=["inicio"])
def inicio():
    return {"mensaje": "API Mi Proyecto activa", "documentacion": "/docs", "estado": "ok"}

@app.get("/health", tags=["salud"])
def salud():
    return {"estado": "ok"}

@app.post("/tareas", response_model=Tarea, status_code=status.HTTP_201_CREATED, tags=["tareas"])
def crear_tarea(datos: TareaEntrada):
    global _siguiente_id
    tarea = Tarea(id=_siguiente_id, **datos.model_dump())
    _tareas[_siguiente_id] = tarea
    _siguiente_id += 1
    return tarea

@app.get("/tareas", response_model=list[Tarea], tags=["tareas"])
def listar_tareas():
    return list(_tareas.values())

@app.get("/tareas/{tarea_id}", response_model=Tarea, tags=["tareas"])
def obtener_tarea(tarea_id: int):
    tarea = _tareas.get(tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea

@app.put("/tareas/{tarea_id}", response_model=Tarea, tags=["tareas"])
def actualizar_tarea(tarea_id: int, datos: TareaEntrada):
    if tarea_id not in _tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    tarea = Tarea(id=tarea_id, **datos.model_dump())
    _tareas[tarea_id] = tarea
    return tarea

@app.delete("/tareas/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tareas"])
def eliminar_tarea(tarea_id: int):
    if _tareas.pop(tarea_id, None) is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return None
