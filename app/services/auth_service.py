import os
from pydantic import EmailStr
from passlib.context import CryptContext
from jose import jwt
from time import time
from app.core.login_limiter import check_login_attempts
from app.core.audit import log_change
from app.core.captcha import verify_captcha
from app.core.logging_config import setup_logging
from app.domain.security_fields import SecurityFields
from app.infrastructure.firebase_client import create_firebase_user
from app.core.security import verify_password, create_access_token

setup_logging()

class User:
	def __init__(self, email, hashed_password, security_fields=None):
		self.email = email
		self.hashed_password = hashed_password
		self.token = None
		self.security_fields = security_fields or SecurityFields()

def get_user_by_email(email: EmailStr):
	# Usuario de ejemplo para pruebas
	if email == "test@example.com":
		# Contraseña: "testpassword"
		hashed = CryptContext(schemes=["bcrypt"]).hash("testpassword")
		return User(email, hashed)
	return None

def register_user(email: EmailStr, password: str, captcha_token: str = None, extra_data: dict = None, use_firebase: bool = False):
	if captcha_token and not verify_captcha(captcha_token):
		raise Exception("Captcha inválido")
	hashed = CryptContext(schemes=["bcrypt"]).hash(password)
	if use_firebase:
		user = create_firebase_user(email, password, extra_data)
		log_change(user.uid, "register", "firebase")
		return user
	# Local DB (ejemplo)
	user = User(email, hashed, SecurityFields(**(extra_data or {})))
	log_change(email, "register", "local")
	return user

def authenticate_user(email: EmailStr, password: str, captcha_token: str = None):
	check_login_attempts(email)
	if captcha_token and not verify_captcha(captcha_token):
		log_change(email, "login_fail", "captcha")
		return None
	user = get_user_by_email(email)
	if not user or not verify_password(password, user.hashed_password):
		log_change(email, "login_fail", "bad_credentials")
		return None
	user.token = create_access_token({"sub": user.email})
	user.security_fields.last_login = str(time())
	log_change(email, "login_success")
	return user
