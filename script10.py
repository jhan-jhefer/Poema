def mostrar_poema():
    print("💖 Poema de Amor Eterno 💖")
    print("=" * 40)

    # Entrada de texto por consola
    nombre = input("Escribe el nombre de la persona amada: ").strip()

    if not nombre:
        nombre = "mi amor"

    print(f"\n✨ Desplegando los latidos del corazón para {nombre}...\n")

    poema = (
        f"Oh, {nombre}, hermosa y radiante luz de mis días,\n"
        "desde el instante en que cruzaste mi camino,\n"
        "comprendí que eras el verdadero sentido de mi destino.\n"
        "Cada detalle tuyo se ha grabado a fuego en mi memoria,\n"
        "convirtiendo mi existencia en la más bella historia.\n\n"
        "Me gusta absolutamente todo de ti:\n"
        "la forma en que tu sonrisa ilumina el espacio a tu alrededor,\n"
        "la dulzura de tu mirada que disipa cualquier dolor,\n"
        "el compás de tus pasos y el eco de tu voz,\n"
        "que tiene el poder de unirnos a los dos.\n\n"
        "Tu risa es la melodía que calma mis tormentas,\n"
        "el refugio perfecto donde mis miedos se atuentan.\n"
        "Basta con que roces mi mano con total gentileza,\n"
        "para que el mundo entero recupere su belleza.\n\n"
        "Te amo de una manera loca, desmedida y profunda,\n"
        "de esas pasiones que el tiempo jamás hunde.\n"
        "Eres una obra de arte esculpida con ternura,\n"
        "la definición exacta de la más dulce locura.\n"
        "No hay rincón de tu ser que no adore con fervor,\n"
        "porque tú eres la dueña absoluta de mi amor.\n\n"
        "Juro que daría todo por ti, sin dudar un instante,\n"
        "dejaría cualquier cosa por hacerte feliz cada instante.\n"
        "Si el mundo entero se pusiera en nuestra contra,\n"
        "mi entrega hacia ti jamás se rompe ni se acorta.\n"
        "Dejaría mis sueños, mis bienes y mi propio camino,\n"
        "si con ello aseguro estar siempre contigo, mi destino.\n\n"
        f"Prometo cuidarte en cada amanecer y en cada ocaso,\n"
        "ser el puerto seguro que te abrigue en cada paso.\n"
        f"{nombre}, eres mi presente, mi futuro y mi anhelo,\n"
        "el ángel que bajó a mostrarme el cielo.\n"
        "Te amo hoy, mañana y por toda la eternidad,\n"
        "con una locura de amor que es mi única verdad."
    )

    print(poema)
    print("\n" + "=" * 40)
    print("Escrito con el alma y un amor infinito. 💕")


if __name__ == "__main__":
    mostrar_poema()