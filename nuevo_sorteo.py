"""
Genera el sorteo del amigo secreto para un año nuevo.

Uso (desde la carpeta del proyecto):
    python nuevo_sorteo.py            -> sorteo del año actual, evitando las parejas del año anterior
    python nuevo_sorteo.py 2026 2025  -> año nuevo y año anterior explícitos

- No muestra las parejas en pantalla (para que siga siendo secreto).
- Si ya existe un sorteo para ese año, no hace nada (evita duplicados).
"""
import sys
import random
import datetime as dt

from OrganizacionController import supabase, encriptar_texto, desencriptar_texto

FAMILIA = ["Heber", "Aaron", "Dama", "Seve", "Gerson"]
MAX_INTENTOS = 10_000


def parejas_del_anio(anio):
    data = supabase.table("Organizacion").select("regala, regalado").eq("año", anio).execute()
    return {desencriptar_texto(f["regala"]): desencriptar_texto(f["regalado"]) for f in data.data}


def sortear(anterior):
    for _ in range(MAX_INTENTOS):
        mezclado = FAMILIA[:]
        random.shuffle(mezclado)
        nuevo = dict(zip(FAMILIA, mezclado))
        if all(r != d and anterior.get(r) != d for r, d in nuevo.items()):
            return nuevo
    raise RuntimeError("No se encontró una combinación válida; revisa la lista FAMILIA.")


def main():
    anio_nuevo = int(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now().year
    anio_anterior = int(sys.argv[2]) if len(sys.argv) > 2 else anio_nuevo - 1

    existentes = supabase.table("Organizacion").select("id").eq("año", anio_nuevo).execute()
    if existentes.data:
        print(f"Ya existe un sorteo para {anio_nuevo} ({len(existentes.data)} filas). No se hizo nada.")
        return

    anterior = parejas_del_anio(anio_anterior)
    print(f"Sorteo {anio_anterior}: {len(anterior)} parejas leídas (se evitarán).")

    nuevo = sortear(anterior)
    filas = [
        {"año": anio_nuevo, "regala": encriptar_texto(r), "regalado": encriptar_texto(d)}
        for r, d in nuevo.items()
    ]
    supabase.table("Organizacion").insert(filas).execute()
    print(f"Sorteo {anio_nuevo} generado: {len(filas)} asignaciones guardadas (encriptadas).")


if __name__ == "__main__":
    main()
