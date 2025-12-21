from supabase import create_client, Client
import random 
from cryptography.fernet import Fernet

SUPABASE_URL = "https://cfqlyeudnjkvanxppdxw.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNmcWx5ZXVkbmprdmFueHBwZHh3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYxMDEyMzAsImV4cCI6MjA4MTY3NzIzMH0.8yV65Liy7cvmziOU8P-0S5UhOjPZauclrtiGvSw4u0U"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
KEY = b'XUTLs2RRSSAP_KnBOrwmSjjCXRyCNlEfZSATYgI39aE='
fernet = Fernet(KEY)

familia = ["Heber", "Aaron", "Dama", "Seve", "Gerson"]

def generar_primer_sorteo(anio):
    mezclado = familia[:]
    random.shuffle(mezclado)

    for regala, regalado in zip(familia, mezclado):
        if regala == regalado:
            return generar_primer_sorteo(anio)

    for regala, regalado in zip(familia, mezclado):
        supabase.table("Organizacion").insert({
            "año": anio,
            "regala": fernet.encrypt(regala.encode()).decode(),
            "regalado": fernet.encrypt(regalado.encode()).decode()
        }).execute()

    print(" Primer sorteo generado")

def generar_nuevo_sorteo(anio_nuevo, anio_anterior):
    # Leer sorteo anterior
    data = supabase.table("Organizacion") \
        .select("regala, regalado") \
        .eq("año", anio_anterior) \
        .execute()

    regala_anterior = {}

    for fila in data.data:
        regala = fernet.decrypt(fila["regala"].encode()).decode()
        regalado = fernet.decrypt(fila["regalado"].encode()).decode()
        regala_anterior[regala] = regalado

    while True:
        mezclado = familia[:]
        random.shuffle(mezclado)
        valido = True
        nuevo = {}

        for giver, receiver in zip(familia, mezclado):
            if giver == receiver:
                valido = False
                break
            if regala_anterior.get(giver) == receiver:
                valido = False
                break
            nuevo[giver] = receiver

        if valido:
            break

    for regala, regalado in nuevo.items():
        supabase.table("Organizacion").insert({
            "año": anio_nuevo,
            "regala": fernet.encrypt(regala.encode()).decode(),
            "regalado": fernet.encrypt(regalado.encode()).decode()
        }).execute()

    print(" Nuevo sorteo generado")

# Ejemplo de uso
generar_nuevo_sorteo(2025, 2024)