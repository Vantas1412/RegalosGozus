from cryptography.fernet import Fernet

# Generar SOLO UNA VEZ
#print(Fernet.generate_key())

KEY = b'XUTLs2RRSSAP_KnBOrwmSjjCXRyCNlEfZSATYgI39aE='
fernet = Fernet(KEY)
