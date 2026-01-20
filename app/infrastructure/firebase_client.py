import firebase_admin
from firebase_admin import credentials, auth, firestore

cred = credentials.Certificate('firebase_service_account.json')
app = firebase_admin.initialize_app(cred)
db = firestore.client()

# Ejemplo de función para crear usuario en Firebase
def create_firebase_user(email, password, extra_data=None):
    user = auth.create_user(email=email, password=password)
    if extra_data:
        db.collection('users').document(user.uid).set(extra_data)
    return user
