from app.domain.security_fields import SecurityFields

class User:
    def __init__(self, email: str, hashed_password: str, security_fields=None):
        self.email = email
        self.hashed_password = hashed_password
        self.token = None
        self.security_fields = security_fields or SecurityFields()
