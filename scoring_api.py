from fastapi import FastAPI
from pydantic import BaseModel


# Inicializamos la API
app = FastAPI()

# Definimos el modelo de entrada
class Cliente(BaseModel):
    dias_mora: int
    num_entidades: int
    calificacion_central_riesgos: str
    cuotas_pagadas: int
    incremento_fis: bool
    deuda_creciente: bool
    opinion_experto: str
    problemas_liquidez: bool

# Función de scoring
def calcular_puntaje(dias_mora, num_entidades, calificacion_central_riesgos, cuotas_pagadas, incremento_fis, deuda_creciente, opinion_experto, problemas_liquidez):
    puntaje = 0

# Variable por dias en mora:
    if dias_mora < 2:
        puntaje += 20
        print("Mora: +20")
    elif 3 <= dias_mora <= 5:
        puntaje += 15
        print("Mora: +15")
    elif 6 <= dias_mora <= 8:
        puntaje += 10
        print("Mora: +10")
    else:
        puntaje += 5
        print("Mora: +5")

# Variable por numero de IFIs:
    if num_entidades <= 1:
        puntaje += 15
        print("Entidades: +15")
    elif num_entidades <= 3:
        puntaje += 10
        print("Entidades: +10")
    else:
        puntaje += 5
        print("Entidades: +5")

# Variable por calificacion en Centrales de Riesgos:
    if calificacion_central_riesgos == "Mas de 18 meses 100% normal":
        puntaje += 25
        print("Calificación: +25")
    elif calificacion_central_riesgos == "De 06 a 12 meses 100% normal":
        puntaje += 20
        print("Calificación: +20")
    elif calificacion_central_riesgos == "Menos de 06 meses 100% normal":
        puntaje += 10
        print("Calificación: +10")

# Variable del numero de cuotas pagadas del credito a resolver:
    if cuotas_pagadas >= 9:
        puntaje += 15
        print("Cuotas: +15")
    elif 3 <= cuotas_pagadas <= 8:
        puntaje += 10
        print("Cuotas: +10")
    else:
        puntaje += 5
        print("Cuotas: +5")

# Variable si hay incremento de IFIs en los ultimos 06 meses:
    if incremento_fis:
        puntaje += 0
        print("Incremento FIS: +0")
    else:
        puntaje += 10
        print("Incremento FIS: +10")

# Variable si hay incremento de deuda en los ultimos 06 meses:
    if deuda_creciente:
        puntaje += 0
        print("Deuda creciente: +0")
    else:
        puntaje += 10
        print("Deuda creciente: +10")

# Variable si es recomendado por un asesor de negocios:
    if opinion_experto.strip().lower() == "favorable":
        puntaje += 25
        print("Experto: +25")
    else:
        puntaje += 10
        print("Experto: +10")

# Variable si el cliente muestra problema de liquidez:
    if problemas_liquidez:
        puntaje += 0
        print("Liquidez: +0")
    else:
        puntaje += 30
        print("Liquidez: +30")


    print(f"Total puntaje: {puntaje}")
    return puntaje

# Función para clasificar riesgo
def clasificar_riesgo(puntaje):
    if puntaje > 115:
        return "Riesgo Muy Bajo", "Aprobado"
    elif 95 <= puntaje <= 115:
        return "Riesgo Moderado", "Evaluar"
    else:
        return " Riesgo Alto", "Rechazar"


# Endpoint para evaluar clientes
@app.post("/evaluar/")
def evaluar_cliente(cliente: Cliente):
    puntaje = calcular_puntaje(
        cliente.dias_mora,
        cliente.num_entidades,
        cliente.calificacion_central_riesgos,
        cliente.cuotas_pagadas,
        cliente.incremento_fis,
        cliente.deuda_creciente,
        cliente.opinion_experto,
        cliente.problemas_liquidez
    )

    categoria, comentario = clasificar_riesgo(puntaje)

    return {
        "puntaje": puntaje,
        "categoria": categoria,
        "comentario": comentario
    }

