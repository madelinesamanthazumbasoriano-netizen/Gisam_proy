import time
try:
    from .Interaccion.entidad import pensamiento_interno
    from .Interaccion.motivacion import actualizar_impulsos
except ImportError:
    from Interaccion.entidad import pensamiento_interno
    from Interaccion.motivacion import actualizar_impulsos

def loop_entidad():
    while True:
        actualizar_impulsos()

        pensamiento = pensamiento_interno()

        if pensamiento:
            print("IA piensa:", pensamiento)

        time.sleep(5)  # ritmo mental
