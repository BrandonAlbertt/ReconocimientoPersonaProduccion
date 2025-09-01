import os
import face_recognition

class FaceManager:
    def __init__(self, carpeta_faces="data/known_faces"):
        self.encodings = []
        self.names = []
        self._cargar_faces(carpeta_faces)

    def _cargar_faces(self, carpeta_faces):
        for archivo in os.listdir(carpeta_faces):
            if archivo.endswith((".jpg", ".jpeg", ".png")):
                nombre = os.path.splitext(archivo)[0]
                ruta = os.path.join(carpeta_faces, archivo)

                imagen = face_recognition.load_image_file(ruta)
                encoding = face_recognition.face_encodings(imagen)[0]

                self.encodings.append(encoding)
                self.names.append(nombre)

    def get_encodings(self):
        return self.encodings, self.names

