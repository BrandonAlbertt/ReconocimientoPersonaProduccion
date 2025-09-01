import cv2
import numpy as np
from fastapi import FastAPI, UploadFile, File
from detector.face_manager import FaceManager
from detector.recognizer import Recognizer

app = FastAPI(title="API de Reconocimiento Facial")

# Cargar rostros conocidos
face_manager = FaceManager("data/known_faces")
encodings, names = face_manager.get_encodings()
recognizer = Recognizer(encodings, names)

@app.get("/")
def root():
    return {"mensaje": "API de Reconocimiento Facial en Producción"}

@app.post("/reconocer/")
async def reconocer(file: UploadFile = File(...)):
    # Leer la imagen subida
    contenido = await file.read()
    np_img = np.frombuffer(contenido, np.uint8)
    frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    # Convertir a RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultados = recognizer.reconocer(rgb)

    return {"resultado": resultados}

