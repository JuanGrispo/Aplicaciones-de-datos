from django.shortcuts import render
from . import utils
from django.http import HttpResponse
import pandas as pd
import io
from django.conf import settings
from django.core.files.storage import FileSystemStorage
import base64
import numpy as np
import soundfile as sf #Necesaria para exportar archivos de audio

def show_signal_app(request):
    options=False
    signal_data=None
    signal_graph1=None
    signal_graph2=None

    return render(request, 'app_signal.html', {'options': options, 'signal_graph1': signal_graph1, 'signal_graph2': signal_graph2})


def import_signal(request):
    options=False
    signal_data=None
    signal_graph1=None
    signal_graph2=None

    if request.method == "POST" and request.FILES.get("signal_file"):
        options=True
        signal_file=request.FILES["signal_file"]


        storage = FileSystemStorage(location=settings.MEDIA_ROOT)

        filename = storage.save(signal_file.name, signal_file)

        file_path = storage.path(filename)

        request.session["signal_path"] = file_path

        #Procedimiento para obtener la señal y sus gráficos
        signal_data,sr,signal_graph1=utils.get_signal_graph(file_path)

        #request.session["signal_file"]=signal_file.to_json()
        request.session["signal"] = signal_data
        request.session["sample_rate"] = sr
        request.session["graph1"]=signal_graph1

        


    return render(request, 'app_signal.html', {'options': options, 'signal_graph1': signal_graph1, 'signal_graph2': signal_graph2,'signal_path':file_path})




def set_graph_options(request):
    options=True
    signal_data=None
    signal_graph1=None
    signal_graph2=None

    if request.method == "POST":
        #obtenemos la señal y la graficamos
        file_path=request.session.get("signal_path")
        signal_data,sr,signal_graph1=utils.get_signal_graph(file_path)

        #obtenemos el gráfico según la opción seleccionada
        graph_option=request.POST.get("graphOption")



        signal_graph2=utils.get_signal_graph_2(signal_data, sr, graph_option)

        

    return render(request, 'app_signal.html', {'options': options, 'signal_graph1': signal_graph1, 'signal_graph2': signal_graph2,'signal_path':file_path})



#COMPLETAR
def set_filter_options(request):
    options=True
    signal_data=None
    signal_graph1=None
    signal_graph2=None

    if request.method == "POST":
        #Opción de filtro seleccionada
        filter_option=request.POST.get("filterOption")
        #Frecuencia de corte para filtros pasabajos y pasaaltos
        cfreq=request.POST.get("cutoff")
        #Frecuencias inferior y superior para seleccionar un rango
        list_freq=[request.POST.get("freqinf"),request.POST.get("freqsup")]

        #obtenemos la señal y la graficamos con el filtro aplicado
        file_path=request.session.get("signal_path")

        #obtenemos el gráfico según la opción seleccionada
        filter_option=request.POST.get("filterOption")

        #función para obtener los espectros de frecuencias de la señal filtrada y la original
        signal_graph1,sr,signal_data=utils.get_filtered_signal(file_path,filter_option,cfreq,list_freq)
        #guardamos en sesión la señal filtrada para que se pueda descargar
        request.session["signal"] = signal_data
        request.session["sample_rate"] = sr
        request.session["graph1"]=signal_graph1

        

    return render(request, 'app_signal.html', {'options': options, 'signal_graph1': signal_graph1, 'signal_graph2': signal_graph2})


def download_signal(request):
    options=True
    signal_data=None
    signal_graph1=None
    signal_graph2=None


    signal_b64 = request.session.get("signal")
    sr = request.session.get("sample_rate")

    if signal_b64 is None or sr is None:
        return HttpResponse("No signal available")

    # convertir base64 a numpy
    signal_bytes = base64.b64decode(signal_b64)
    y = np.frombuffer(signal_bytes, dtype=np.float32)

    # guardar en buffer
    buffer = io.BytesIO()
    sf.write(buffer, y, sr, format='WAV')
    buffer.seek(0)

    # respuesta para descargar
    response = HttpResponse(buffer, content_type='audio/wav')
    response['Content-Disposition'] = 'attachment; filename="processed_signal.wav"'

    return response