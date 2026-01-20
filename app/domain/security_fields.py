# Campos adicionales de seguridad para el modelo User
from pydantic import BaseModel

class SecurityFields(BaseModel):
    last_login: str = None
    failed_attempts: int = 0
    is_locked: bool = False
    two_factor_enabled: bool = False
