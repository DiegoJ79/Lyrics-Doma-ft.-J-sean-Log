import sys
import time

def cantar_linea(texto, velocidad, pausa_despues):
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(velocidad)
    print() 
    time.sleep(pausa_despues)

def karaoke_doma_especifico():
    print("--- KARAOKE: DOMA (Josean Log) ---")
    print("Prepárate...\n")
    time.sleep(2)

    estrofa = [
        ("Debo interpretar tus gritos", 0.09, 0.9),
        ("Tus llamadas, tus caricias entre cortadas", 0.09, 0.9),
        ("y tus arranques de pasión", 0.10, 2.5),
        ("Debo buscar dentro de tanto desperfecto", 0.09, 1.5),
        ("La moraleja de este cuento", 0.09, 1.1),
        ("Debo domar tu corazón", 0.14, 2.0)
    ]

    for linea, vel, espera in estrofa:
        cantar_linea(linea, vel, espera)

if __name__ == "__main__":
    try:
        karaoke_doma_especifico()
    except KeyboardInterrupt:
        print("\n\nSesión de karaoke terminada.")