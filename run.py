from app.senal.senal import Senal 
from app.analizador.analizador import Paola
from app.puertos.puertos import Puertos
from app.graficador.graficador import GraficadorFFT

puertos = Puertos()
raspberry = Senal()

# Mostrar puertos disponibles
puertos_disponibles = puertos.puertos_disponibles()
for puerto in puertos_disponibles:
    print(puerto)

muestras = raspberry.leer_valores()
linea = raspberry.leer_linea()
print(muestras)

ff = Paola(muestras)
complejos = ff.fft()

if len(muestras) > 1:
    graficos = GraficadorFFT(muestras)
    graficos.graph_magnitude_spectrum()
else:
    print("No hay muestras")
