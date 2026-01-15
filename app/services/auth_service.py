import os
from pydantic import EmailStr
from passlib.context import CryptContext
import jwt
from time import time

# Gestión segura de secretos
SECRET_KEY = os.getenv("SECRET_KEY", "testsecret")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Limitar intentos de login (simple, en memoria)
LOGIN_ATTEMPTS = {}
MAX_ATTEMPTS = 5
LOCK_TIME = 300  # segundos

class User:
	def __init__(self, email, hashed_password):
		self.email = email
		self.hashed_password = hashed_password
		self.token = None

def get_user_by_email(email: EmailStr):
	# Usuario de ejemplo para pruebas
	if email == "test@example.com":
		# Contraseña: "testpassword"
		hashed = pwd_context.hash("testpassword")
		return User(email, hashed)
	return None

def verify_password(plain_password, hashed_password):
	return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict):
	return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def authenticate_user(email: EmailStr, password: str):
	now = time()
	# Verificar si el usuario está bloqueado
	if email in LOGIN_ATTEMPTS:
		attempts, last_fail = LOGIN_ATTEMPTS[email]
		if attempts >= MAX_ATTEMPTS and now - last_fail < LOCK_TIME:
			return None  # Usuario bloqueado temporalmente
		elif now - last_fail >= LOCK_TIME:
			LOGIN_ATTEMPTS[email] = (0, 0)

	user = get_user_by_email(email)
	if not user or not verify_password(password, user.hashed_password):
		# Registrar intento fallido
		if email in LOGIN_ATTEMPTS:
			attempts, _ = LOGIN_ATTEMPTS[email]
			LOGIN_ATTEMPTS[email] = (attempts + 1, now)
		else:
			LOGIN_ATTEMPTS[email] = (1, now)
		return None
	# Resetear intentos al éxito
	LOGIN_ATTEMPTS[email] = (0, 0)
	user.token = create_access_token({"sub": user.email})
	return user
