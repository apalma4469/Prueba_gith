from functools import reduce
from typing import Tuple, Callable, Dict, Any

# =====================================================================
# 1. DATOS INMUTABLES (Tuplas para evitar modificaciones accidentales)
# =====================================================================
ESTUDIANTES: Tuple[str, ...] = (
    "Ana Torres",
    "Carlos Mendoza",
    "Beatriz Ponce",
    "Diego Zambrano",
    "Elena Cedeño",
    "Fernando Vega",
)

# Notas: (Parcial 1, Parcial 2, Proyecto Final)
NOTAS: Tuple[Tuple[float, float, float], ...] = (
    (8.5, 9.0, 9.5),
    (5.0, 6.2, 5.8),
    (9.2, 9.5, 9.8),
    (6.8, 7.0, 7.2),
    (4.5, 5.0, 6.0),
    (7.5, 8.0, 8.5),
)

MINIMO_APROBACION: float = 7.0


# =====================================================================
# 2. FUNCIONES PURAS (Sin efectos secundarios)
# =====================================================================
def calcular_promedio(notas: Tuple[float, ...]) -> float:
    """Suma las notas con reduce y devuelve el promedio redondeado."""
    total = reduce(lambda acc, n: acc + n, notas, 0.0)
    return round(total / len(notas), 2) if notas else 0.0


def obtener_estado(promedio: float, minimo: float) -> str:
    """Evalúa si el estudiante aprueba o reprueba sin alterar estado externo."""
    return "Aprobado" if promedio >= minimo else "Reprobado"


# =====================================================================
# 3. FUNCIONES DE ORDEN SUPERIOR Y PRIMERA CLASE
# =====================================================================
def procesar_estudiante(
    registro_crudo: Tuple[str, Tuple[float, float, float]],
    fn_promedio: Callable[[Tuple[float, ...]], float],
    minimo: float,
) -> Dict[str, Any]:
    """Recibe una función como parámetro y retorna un nuevo diccionario."""
    nombre, calificaciones = registro_crudo
    promedio = fn_promedio(calificaciones)
    return {
        "nombre": nombre,
        "calificaciones": calificaciones,
        "promedio": promedio,
        "estado": obtener_estado(promedio, minimo),
    }


def aplicar_punto_extra(registro: Dict[str, Any], extra: float) -> Dict[str, Any]:
    """Retorna una copia nueva con el bono aplicado (inmutabilidad)."""
    nuevo_prom = min(10.0, round(registro["promedio"] + extra, 2))
    return {
        **registro,
        "promedio": nuevo_prom,
        "estado": obtener_estado(nuevo_prom, MINIMO_APROBACION),
    }


# =====================================================================
# 4. FLUJO PRINCIPAL DECLARATIVO (zip, map, filter, reduce, lambda)
# =====================================================================
def main() -> None:
    # 1. Emparejar estudiantes y notas con zip
    datos_unidos = tuple(zip(ESTUDIANTES, NOTAS))

    # 2. Función de primera clase asignada a variable
    calculo_elegido: Callable[[Tuple[float, ...]], float] = calcular_promedio

    # 3. Construir registros con map + lambda + función de orden superior
    actas = tuple(
        map(
            lambda item: procesar_estudiante(item, calculo_elegido, MINIMO_APROBACION),
            datos_unidos,
        )
    )

    # 4. Filtrar aprobados y reprobados con filter + lambda
    aprobados = tuple(filter(lambda r: r["estado"] == "Aprobado", actas))
    reprobados = tuple(filter(lambda r: r["estado"] == "Reprobado", actas))

    # 5. Calcular promedio general del curso con map + reduce
    promedios_curso = tuple(map(lambda r: r["promedio"], actas))
    promedio_general = calcular_promedio(promedios_curso)

    # 6. Obtener mejor nota con reduce
    mejor = reduce(
        lambda a, b: b if b["promedio"] > a["promedio"] else a,
        actas,
    )

    # 7. Simulación inmutable con +0.5 puntos extra
    actas_bonificadas = tuple(map(lambda r: aplicar_punto_extra(r, 0.5), actas))

    # Formateo de salida sin ciclos for/while usando map + join
    formatear = lambda lista: "\n".join(
        map(
            lambda r: f"{r['nombre']:<16} | Notas: {r['calificaciones']} | "
                      f"Prom: {r['promedio']} | {r['estado']}",
            lista,
        )
    )

    print("=== ACTAS FINALES (DATOS ORIGINALES INTACTOS) ===")
    print(formatear(actas))
    print(f"\nPromedio general: {promedio_general}")
    print(f"Mejor estudiante: {mejor['nombre']} ({mejor['promedio']})")
    print(f"Aprobados: {len(aprobados)} | Reprobados: {len(reprobados)}")

    print("\n=== SIMULACIÓN CON +0.5 PUNTOS (NUEVA ESTRUCTURA) ===")
    print(formatear(actas_bonificadas))


if __name__ == "__main__":
    main()