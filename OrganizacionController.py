from supabase import create_client, Client
from cryptography.fernet import Fernet

# Configuración
SUPABASE_URL = "https://cfqlyeudnjkvanxppdxw.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNmcWx5ZXVkbmprdmFueHBwZHh3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYxMDEyMzAsImV4cCI6MjA4MTY3NzIzMH0.8yV65Liy7cvmziOU8P-0S5UhOjPZauclrtiGvSw4u0U"
KEY = b'XUTLs2RRSSAP_KnBOrwmSjjCXRyCNlEfZSATYgI39aE='

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
fernet = Fernet(KEY)

# ============ FUNCIONES DE ENCRIPTACIÓN ============
def encriptar_texto(texto):
    """Encripta un texto usando Fernet"""
    try:
        texto_bytes = texto.encode('utf-8')
        texto_encriptado = fernet.encrypt(texto_bytes)
        return texto_encriptado.decode('utf-8')
    except Exception as e:
        print(f"✗ Error al encriptar: {e}")
        return None

def desencriptar_texto(texto_encriptado):
    """Desencripta un texto usando Fernet"""
    try:
        texto_bytes = texto_encriptado.encode('utf-8')
        texto_desencriptado = fernet.decrypt(texto_bytes)
        return texto_desencriptado.decode('utf-8')
    except Exception as e:
        print(f"✗ Error al desencriptar: {e}")
        return None

# ============ INSERTAR ============
def insertar_organizacion(año, regala, regalado):
    """
    Inserta una nueva asignación de regalo encriptada
    
    Args:
        año: Año de la organización
        regala: Nombre de quien regala (se encriptará)
        regalado: Nombre de quien recibe el regalo (se encriptará)
    
    Returns:
        El registro insertado o None si hay error
    """
    try:
        regala_encriptado = encriptar_texto(regala)
        regalado_encriptado = encriptar_texto(regalado)
        
        if not regala_encriptado or not regalado_encriptado:
            print("✗ Error al encriptar los datos")
            return None
        
        data = {
            "año": año,
            "regala": regala_encriptado,
            "regalado": regalado_encriptado
        }
        
        response = supabase.table("Organizacion").insert(data).execute()
        print(f"✓ Registro insertado: {regala} regala a {regalado}")
        return response.data
    except Exception as e:
        print(f"✗ Error al insertar: {e}")
        return None

# ============ EDITAR ============
def editar_organizacion(id_org, nuevo_año=None, nuevo_regala=None, nuevo_regalado=None):
    """
    Edita una organización existente
    
    Args:
        id_org: ID del registro a editar
        nuevo_año: Nuevo año (opcional)
        nuevo_regala: Nuevo nombre de quien regala (opcional)
        nuevo_regalado: Nuevo nombre de quien recibe (opcional)
    
    Returns:
        El registro actualizado o None si hay error
    """
    try:
        data = {}
        
        if nuevo_año is not None:
            data["año"] = nuevo_año
        
        if nuevo_regala is not None:
            regala_encriptado = encriptar_texto(nuevo_regala)
            if regala_encriptado:
                data["regala"] = regala_encriptado
        
        if nuevo_regalado is not None:
            regalado_encriptado = encriptar_texto(nuevo_regalado)
            if regalado_encriptado:
                data["regalado"] = regalado_encriptado
        
        if not data:
            print("⚠ No hay datos para actualizar")
            return None
        
        response = supabase.table("Organizacion").update(data).eq("id", id_org).execute()
        
        if response.data:
            print(f"✓ Registro ID {id_org} actualizado correctamente")
            return response.data
        else:
            print(f"⚠ No se encontró registro con ID {id_org}")
            return None
    except Exception as e:
        print(f"✗ Error al editar: {e}")
        return None

# ============ ELIMINAR ============
def eliminar_organizacion(id_org):
    """
    Elimina una organización por su ID
    
    Args:
        id_org: ID del registro a eliminar
    
    Returns:
        True si se eliminó correctamente, False en caso contrario
    """
    try:
        response = supabase.table("Organizacion").delete().eq("id", id_org).execute()
        
        if response.data:
            print(f"✓ Registro ID {id_org} eliminado correctamente")
            return True
        else:
            print(f"⚠ No se encontró registro con ID {id_org}")
            return False
    except Exception as e:
        print(f"✗ Error al eliminar: {e}")
        return False

# ============ OBTENER POR REGALA ============
def obtener_destinatario_regalo(nombre_quien_regala, año=None):
    """
    Obtiene a quién le debe dar el regalo una persona específica
    
    Args:
        nombre_quien_regala: Nombre de la persona que regala
        año: Año específico (opcional, si no se proporciona busca en todos)
    
    Returns:
        El nombre de la persona que recibe el regalo o None si no se encuentra
    """
    try:
        # Obtener todos los registros (filtrado por año si se proporciona)
        query = supabase.table("Organizacion").select("*")
        
        if año is not None:
            query = query.eq("año", año)
        
        response = query.execute()
        
        # Buscar el registro desencriptando cada uno
        for registro in response.data:
            regala_desencriptado = desencriptar_texto(registro['regala'])
            
            if regala_desencriptado and regala_desencriptado.lower() == nombre_quien_regala.lower():
                regalado_desencriptado = desencriptar_texto(registro['regalado'])
                
                print(f"✓ {nombre_quien_regala} debe regalar a: {regalado_desencriptado}")
                
                return {
                    "id": registro['id'],
                    "año": registro['año'],
                    "regala": regala_desencriptado,
                    "regalado": regalado_desencriptado
                }
        
        print(f"⚠ No se encontró asignación para {nombre_quien_regala}")
        return None
    except Exception as e:
        print(f"✗ Error al buscar destinatario: {e}")
        return None

# ============ CONSULTAS ADICIONALES ============
def obtener_todas_organizaciones(año=None):
    """
    Obtiene todas las organizaciones desencriptadas
    
    Args:
        año: Filtrar por año específico (opcional)
    
    Returns:
        Lista de organizaciones desencriptadas
    """
    try:
        query = supabase.table("Organizacion").select("*")
        
        if año is not None:
            query = query.eq("año", año)
        
        response = query.execute()
        
        organizaciones_desencriptadas = []
        for registro in response.data:
            organizaciones_desencriptadas.append({
                "id": registro['id'],
                "año": registro['año'],
                "regala": desencriptar_texto(registro['regala']),
                "regalado": desencriptar_texto(registro['regalado'])
            })
        
        return organizaciones_desencriptadas
    except Exception as e:
        print(f"✗ Error al obtener organizaciones: {e}")
        return []

def obtener_organizacion_por_id(id_org):
    """Obtiene una organización específica por ID (desencriptada)"""
    try:
        response = supabase.table("Organizacion").select("*").eq("id", id_org).execute()
        
        if response.data:
            registro = response.data[0]
            return {
                "id": registro['id'],
                "año": registro['año'],
                "regala": desencriptar_texto(registro['regala']),
                "regalado": desencriptar_texto(registro['regalado'])
            }
        return None
    except Exception as e:
        print(f"✗ Error al obtener organización: {e}")
        return None


    
