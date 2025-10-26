
import firebase_admin
from firebase_admin import credentials, db


cred = credentials.Certificate(r"C:\Users\juana\OneDrive\Documentos\Universidad\POO\Ejercicio polimorfismo\credential.json")


firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://console.firebase.google.com/u/1/project/test-poo-25419/database/test-poo-25419-default-rtdb/data/~2F?hl=es-419' 
})


def registrar_accion(animal, accion):
    ref = db.reference('acciones')
    ref.push({
        'animal': animal,
        'accion': accion
    })
