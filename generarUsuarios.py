from supabase import create_client, Client
import random as r
SUPABASE_URL = "https://cfqlyeudnjkvanxppdxw.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNmcWx5ZXVkbmprdmFueHBwZHh3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYxMDEyMzAsImV4cCI6MjA4MTY3NzIzMH0.8yV65Liy7cvmziOU8P-0S5UhOjPZauclrtiGvSw4u0U"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def generarcontraseña(nombre):
    return f"{nombre}{int(r.randrange(100,151))}"

familia = ["Heber", "Aaron", "Dama", "Seve", "Gerson"]

for miembro in familia:
    data = {
        "Nombre": miembro,
        "Contraseña": generarcontraseña(miembro)
    }
    supabase.table("usuario").insert(data).execute()