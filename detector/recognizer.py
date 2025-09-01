import face_recognition

class Recognizer:
    def __init__(self, encodings, names):
        self.encodings = encodings
        self.names = names

    def reconocer(self, frame_rgb):
        ubicaciones = face_recognition.face_locations(frame_rgb)
        encodings = face_recognition.face_encodings(frame_rgb, ubicaciones)

        resultados = []
        for encoding, ubicacion in zip(encodings, ubicaciones):
            coincidencias = face_recognition.compare_faces(self.encodings, encoding)
            nombre = "Desconocido"

            if True in coincidencias:
                indice = coincidencias.index(True)
                nombre = self.names[indice]

            resultados.append({"nombre": nombre, "ubicacion": ubicacion})

        return resultados

