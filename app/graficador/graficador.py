import matplotlib.pyplot as plt
from app.analizador.analizador import Paola 

class GraficadorFFT:
    def __init__(self, señal, fs=1.0):
        self.tf = Paola(señal)
        self.tf.fft()
        self.magnitudes = self.tf.obtener_magnitudes()
        self.fases = self.tf.obtener_fases()
        self.fs = fs
        self.N = len(señal)

    def graficar(self):
        plt.subplot(2, 1, 1)
        plt.title("Magnitud de la Transformada")
        plt.plot(self.magnitudes, marker="o", color="blue")

        plt.subplot(2, 1, 2)
        plt.title("Fase de la Transformada")
        plt.plot(self.fases, marker="o", color="orange")

        plt.tight_layout()
        plt.show()

    def graficar_fft_completa(self):
        fft_resultado = self.tf.fft()
        parte_real = [z.real for z in fft_resultado]
        parte_imaginaria = [z.imag for z in fft_resultado]

        freqs = [(self.fs * k) / self.N for k in range(self.N)]

        plt.figure(figsize=(10, 6))

        plt.subplot(2, 1, 1)
        plt.title("Parte real de la FFT")
        plt.plot(freqs, parte_real, color="green")

        plt.subplot(2, 1, 2)
        plt.title("Parte imaginaria de la FFT")
        plt.plot(freqs, parte_imaginaria, color="red")

        plt.tight_layout()
        plt.show()