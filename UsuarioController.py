from supabase import create_client, Client
import random as r

SUPABASE_URL = "https://cfqlyeudnjkvanxppdxw.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNmcWx5ZXVkbmprdmFueHBwZHh3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYxMDEyMzAsImV4cCI6MjA4MTY3NzIzMH0.8yV65Liy7cvmziOU8P-0S5UhOjPZauclrtiGvSw4u0U"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def generarcontraseña(nombre):
    return f"{nombre}{int(r.randrange(100,151))}"

# ============ INSERTAR ============
def insertar_usuario(nombre, contraseña=None):
    """
    Inserta un nuevo usuario en la tabla
    
    Args:
        nombre: Nombre del usuario
        contraseña: Contraseña (opcional, se genera automáticamente si no se proporciona)
    
    Returns:
        El usuario insertado o None si hay error
    """
    try:
        if contraseña is None:
            contraseña = generarcontraseña(nombre)
        
        data = {
            "Nombre": nombre,
            "Contraseña": contraseña
        }
        
        response = supabase.table("usuario").insert(data).execute()
        print(f"✓ Usuario '{nombre}' insertado correctamente")
        return response.data
    except Exception as e:
        print(f"✗ Error al insertar usuario: {e}")
        return None

# ============ EDITAR ============
def editar_usuario(id_usuario, nuevo_nombre=None, nueva_contraseña=None, cambio=None):
    """
    Edita un usuario existente
    
    Args:
        id_usuario: ID del usuario a editar
        nuevo_nombre: Nuevo nombre (opcional)
        nueva_contraseña: Nueva contraseña (opcional)
        cambio: Estado del campo Cambio (opcional)
    
    Returns:
        El usuario actualizado o None si hay error
    """
    try:
        data = {}
        
        if nuevo_nombre is not None:
            data["Nombre"] = nuevo_nombre
        
        if nueva_contraseña is not None:
            data["Contraseña"] = nueva_contraseña
            # Si cambia la contraseña, actualizar Cambio a True automáticamente
            data["Cambio"] = True
        
        if cambio is not None:
            data["Cambio"] = cambio
        
        if not data:
            print("⚠ No hay datos para actualizar")
            return None
        
        response = supabase.table("usuario").update(data).eq("id", id_usuario).execute()
        
        if response.data:
            print(f"✓ Usuario ID {id_usuario} actualizado correctamente")
            return response.data
        else:
            print(f"⚠ No se encontró usuario con ID {id_usuario}")
            return None
    except Exception as e:
        print(f"✗ Error al editar usuario: {e}")
        return None

# ============ ELIMINAR ============
def eliminar_usuario(id_usuario):
    """
    Elimina un usuario por su ID
    
    Args:
        id_usuario: ID del usuario a eliminar
    
    Returns:
        True si se eliminó correctamente, False en caso contrario
    """
    try:
        response = supabase.table("usuario").delete().eq("id", id_usuario).execute()
        
        if response.data:
            print(f"✓ Usuario ID {id_usuario} eliminado correctamente")
            return True
        else:
            print(f"⚠ No se encontró usuario con ID {id_usuario}")
            return False
    except Exception as e:
        print(f"✗ Error al eliminar usuario: {e}")
        return False

# ============ CONSULTAS ADICIONALES ============
def obtener_todos_usuarios():
    """Obtiene todos los usuarios"""
    try:
        response = supabase.table("usuario").select("*").execute()
        return response.data
    except Exception as e:
        print(f"✗ Error al obtener usuarios: {e}")
        return []

def obtener_usuario_por_id(id_usuario):
    """Obtiene un usuario específico por ID"""
    try:
        response = supabase.table("usuario").select("*").eq("id", id_usuario).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"✗ Error al obtener usuario: {e}")
        return None

def obtener_usuario_por_nombre(nombre):
    """Obtiene un usuario por su nombre"""
    try:
        response = supabase.table("usuario").select("*").eq("Nombre", nombre).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"✗ Error al obtener usuario: {e}")
        return None
    
