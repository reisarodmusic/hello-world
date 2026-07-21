#!/usr/bin/env python3
"""Lector de cartas del tarot: tirada de una carta, tres cartas o cruz celta."""

import argparse
import random

PALOS = {
    "Bastos": "acción, energía, creatividad",
    "Copas": "emociones, relaciones, intuición",
    "Espadas": "pensamiento, conflicto, decisiones",
    "Oros": "trabajo, dinero, lo material",
}

VALORES = [
    "As", "Dos", "Tres", "Cuatro", "Cinco", "Seis", "Siete",
    "Ocho", "Nueve", "Diez", "Sota", "Caballo", "Reina", "Rey",
]

ARCANOS_MAYORES = [
    ("El Loco", "nuevos comienzos, espontaneidad, fe en el futuro"),
    ("El Mago", "voluntad, habilidad, manifestación"),
    ("La Sacerdotisa", "intuición, misterio, sabiduría interior"),
    ("La Emperatriz", "abundancia, naturaleza, fertilidad"),
    ("El Emperador", "autoridad, estructura, control"),
    ("El Hierofante", "tradición, conformidad, aprendizaje"),
    ("Los Enamorados", "amor, armonía, elecciones"),
    ("El Carro", "determinación, voluntad, victoria"),
    ("La Fuerza", "coraje, paciencia, autocontrol"),
    ("El Ermitaño", "introspección, soledad, búsqueda interior"),
    ("La Rueda de la Fortuna", "destino, cambio, ciclos"),
    ("La Justicia", "verdad, equilibrio, causa y efecto"),
    ("El Colgado", "sacrificio, nueva perspectiva, pausa"),
    ("La Muerte", "final, transformación, transición"),
    ("La Templanza", "equilibrio, moderación, paciencia"),
    ("El Diablo", "ataduras, materialismo, sombra"),
    ("La Torre", "cambio súbito, revelación, caos"),
    ("La Estrella", "esperanza, inspiración, serenidad"),
    ("La Luna", "ilusión, miedo, subconsciente"),
    ("El Sol", "alegría, éxito, vitalidad"),
    ("El Juicio", "renacimiento, llamado interior, absolución"),
    ("El Mundo", "cumplimiento, integración, viaje completo"),
]

TIRADAS = {
    "una": ["Situación actual"],
    "tres": ["Pasado", "Presente", "Futuro"],
    "cruz": [
        "Situación actual", "Desafío", "Pasado reciente", "Futuro cercano",
        "Consciente / meta", "Subconsciente", "Tu actitud",
        "Influencias externas", "Esperanzas y miedos", "Resultado final",
    ],
}


def crear_mazo():
    mazo = [(nombre, significado) for nombre, significado in ARCANOS_MAYORES]
    for palo, tema in PALOS.items():
        for valor in VALORES:
            mazo.append((f"{valor} de {palo}", tema))
    return mazo


def tirar_cartas(cantidad):
    mazo = crear_mazo()
    cartas = random.sample(mazo, cantidad)
    resultado = []
    for nombre, significado in cartas:
        invertida = random.choice([True, False])
        resultado.append((nombre, significado, invertida))
    return resultado


def mostrar_tirada(tipo):
    posiciones = TIRADAS[tipo]
    cartas = tirar_cartas(len(posiciones))

    print(f"\n=== Tirada de tarot: {tipo} ===\n")
    for posicion, (nombre, significado, invertida) in zip(posiciones, cartas):
        orientacion = "Invertida" if invertida else "Derecha"
        print(f"{posicion}: {nombre} ({orientacion})")
        print(f"  Significado: {significado}\n")


def main():
    parser = argparse.ArgumentParser(description="Lector de cartas del tarot")
    parser.add_argument(
        "--tirada",
        choices=["una", "tres", "cruz"],
        default=None,
        help="Tipo de tirada: una carta, tres cartas o cruz celta "
        "(si no se especifica, se elige una al azar)",
    )
    args = parser.parse_args()
    tipo = args.tirada or random.choice(list(TIRADAS))
    mostrar_tirada(tipo)


if __name__ == "__main__":
    main()
