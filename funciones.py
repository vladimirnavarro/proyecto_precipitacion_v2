# ============================================================
#  MÓDULO: funciones.py
#  Contiene todas las funciones usadas por el programa principal
# ============================================================

def calcular_total(precipitaciones):
    total = 0
    for valor in precipitaciones:
        total = total + valor
    return total

def calcular_promedio(total):
    return total / 7

def clasificar_semana(total):
    if total == 0:
        return "Semana seca (sin lluvia)"
    elif total < 20:
        return "Precipitación muy baja"
    elif total < 60:
        return "Precipitación baja"
    elif total < 120:
        return "Precipitación moderada"
    elif total < 200:
        return "Precipitación alta"
    else:
        return "Precipitación muy alta (posible alerta)"

def generar_barra(valor):
    cantidad_bloques = int(valor / 5)
    return "█" * cantidad_bloques


def obtener_rangos():
    return [
        ("0 mm", "Semana seca"),
        ("0.1 - 19.9 mm", "Precipitación muy baja"),
        ("20.0 - 59.9 mm", "Precipitación baja"),
        ("60.0 - 119.9 mm", "Precipitación moderada"),
        ("120.0 - 199.9 mm", "Precipitación alta"),
        ("200.0 mm o más", "Precipitación muy alta (posible alerta)"),
    ]

def obtener_instrucciones():
    return [
        "1. Seleccione 'Registrar precipitación de la semana'.",
        "2. Ingrese la precipitación de cada día en mm.",
        "   Use punto (.) para decimales: ej. 12.5",
        "3. Si comete un error, revise los valores y vuelva a intentarlo.",
        "4. Al terminar verá el reporte con total, promedio y clasificación.",
        "5. Puede volver al menú principal para registrar una nueva semana o consultar los rangos.",
    ]
