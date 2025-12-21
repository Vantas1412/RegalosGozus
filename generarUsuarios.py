from supabase import create_client, Client
import random as r
SUPABASE_URL = "https://cfqlyeudnjkvanxppdxw.supabase.co"
SUPABASE_KEY = "sb_publishable_E-_LfyYrQ51uobFrvjxmTg_Q2EElWTd"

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