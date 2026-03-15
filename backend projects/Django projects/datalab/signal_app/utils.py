import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter, filtfilt
import librosa
import librosa.display as ld
import numpy as np
import base64
import io

def get_signal_graph(signal_file):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')

        #Cargamos la señal a partir del archivo de audio
        y,sr=librosa.load(signal_file)
        #Convertimos a datos de 64 bits
        signal_bytes = y.tobytes()
        signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")

        # Graficar la señal
        plt.figure(figsize=(6,6))

        ld.waveshow(y,sr=sr)

        plt.title(f"Graph of amplitude vs time in signal")
        plt.xlabel("time (s)")
        plt.ylabel("amplitude")
        plt.grid(True)
        plt.tight_layout()

        # Guardar imagen en memoria
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        image_png = buf.getvalue()
        buf.close()
        #La variable "grafico" es un png con el gráfico de la función
        grafico = base64.b64encode(image_png).decode('utf-8')
        plt.close()

        return signal_b64,sr,grafico
    except Exception as e:
        print("Error: ",e)
        return None,None,None



def get_signal_graph_2(signal_b64,sr,graph_option):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')

        #Convertimos los datos a array de numpy
        signal_bytes = base64.b64decode(signal_b64)
        y = np.frombuffer(signal_bytes, dtype=np.float32)
        
        # Graficar la señal
        plt.figure(figsize=(6,6))

        #Espectrograma
        if graph_option=='sg':
            #Calculamos la STFT (Transformada de Fourier de Tiempo Reducido)
            stft = librosa.stft(y)
            stft_db = librosa.amplitude_to_db(np.abs(stft), ref=np.max) #amplitud en decibelios
            ld.specshow(stft_db, sr=sr, x_axis="time", y_axis="hz") #gráfico
            plt.colorbar(format='%+2.0f dB') #barra de color indicando amplitud en decibelios
            plt.title('Spectrogram')
            plt.xlabel('Time (s)')
            plt.ylabel('Frequency (Hz)')
            plt.tight_layout()

        #Espectro de frecuencias
        if graph_option=='fs':
            #Transformada de Fourier
            fft_y=np.abs(np.fft.fft(y))
            freq=np.fft.fftfreq(len(y),1/sr)
            plt.plot(freq[:len(y)//2], fft_y[:len(y)//2])
            plt.title("Frequency Spectrum")
            plt.xlabel("Frequency [Hz]")
            plt.ylabel("Amplitude")


        plt.grid(True)
        plt.tight_layout()

        # Guardar imagen en memoria
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        image_png = buf.getvalue()
        buf.close()
        #La variable "grafico" es un png con el gráfico de la función
        grafico = base64.b64encode(image_png).decode('utf-8')
        plt.close()

        return grafico
    except Exception as e:
        print("Error: ",e)
        return None






#Función que aplica los filtros a la señal y devuelve los gráficos de la señal original y la filtrada
def get_filtered_signal(signal_file,filter_option,cutoff_freq,list_freq):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')


        #Gráfico de la señal original
        #Cargamos la señal a partir del archivo de audio
        y,sr=librosa.load(signal_file,sr=None)
        #Convertimos a datos de 64 bits
        signal_bytes = y.tobytes()
        signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")

        # Graficar la señal
        plt.figure(figsize=(6,6))

        ld.waveshow(y,sr=sr,label="original signal") #Señal sin filtro


        #Señal filtrada
        cutoff=200 #frecuencia de corte en 200 hz por defecto
        if cutoff_freq:
            cutoff=float(cutoff_freq)
        #Aplicamos el filtro seleccionado
        if filter_option=='lp':
            #Filtro pasa bajos
            # Diseñar filtro
            nsr=0.5*sr #normalizamos frecuencia
            b, a = butter(5, cutoff/nsr, btype='low',analog=False)
            # Aplicar filtro
            y_filtered = filtfilt(b, a, y)
            max_val = np.max(np.abs(y_filtered))
            if max_val > 0:
                y_filtered = y_filtered / max_val

            y_filtered = y_filtered.astype(np.float32)

            signal_bytes = y_filtered.tobytes()
            signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")
        elif filter_option=='hp':
            #Filtro pasa altos
            # Diseñar filtro
            nsr=0.5*sr #normalizamos frecuencia
            b, a = butter(5, cutoff/nsr, btype='high',analog=False)
            y_filtered = filtfilt(b, a, y)
            max_val = np.max(np.abs(y_filtered))
            if max_val > 0:
                y_filtered = y_filtered / max_val

            y_filtered = y_filtered.astype(np.float32)

            signal_bytes = y_filtered.tobytes()
            signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")
        elif filter_option=='bf':
            #Filtro pasa altos
            # Diseñar filtro
            nsr=0.5*sr #normalizamos frecuencia
            f1 = float(list_freq[0])
            f2 = float(list_freq[1])

            if f1 <= 0 or f2 <= 0 or f1 >= f2 or f2 >= nsr: #limitamos el rango de frecuencias para que no sea inconsistente
                raise ValueError("Invalid bandpass frequencies")

            b, a = butter(5, [float(list_freq[0])/nsr,float(list_freq[1])/nsr], btype='band',analog=False)
            y_filtered = filtfilt(b, a, y)
            max_val = np.max(np.abs(y_filtered))
            if max_val > 0:
                y_filtered = y_filtered / max_val

            y_filtered = y_filtered.astype(np.float32)

            signal_bytes = y_filtered.tobytes()
            signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")
        elif filter_option=='n':
            #Filtro que no deja pasar el ruido
            y_filtered = librosa.effects.trim(y, top_db=20)[0] #Elimina partes de la señal que están por debajo de un umbral de decibelios
        elif filter_option=='eq':
            #Ecualización
            y_filtered = librosa.effects.equalizer(y, sr=sr, gain_db=10.0, freq=1000.0) #Aumenta la ganancia en 10 dB a 1000 Hz
        ld.waveshow(y_filtered,sr=sr,label="filtered signal") #Señal con filtro aplicado
        signal_bytes = y_filtered.tobytes()
        signal_b64 = base64.b64encode(signal_bytes).decode("utf-8")

        plt.title(f"Graph of amplitude vs time in signal")
        plt.xlabel("time (s)")
        plt.ylabel("amplitude")
        plt.grid(True)
        plt.legend()
        plt.tight_layout()

        # Guardar imagen en memoria
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        image_png = buf.getvalue()
        buf.close()
        #La variable "grafico" es un png con el gráfico de la función
        grafico = base64.b64encode(image_png).decode('utf-8')
        plt.close()

        return grafico,sr,signal_b64

    except Exception as e:
        print("Error: ",e)
        print("Maximo valor de señal filtrada:",max_val)
        return None,None,None
