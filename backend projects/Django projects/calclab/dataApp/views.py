from django.shortcuts import render
import pandas as pd
from io import StringIO
import numpy as np
from . import utils

# Create your views here. IMPORTANTE, NO HACE FALTA PONER "TEMPLATES" EN LA RUTA
def showDataIndex(request):

    #Aca almacenamos la tabla en formato html
    tabla=None
    #Aca almacenamos la tabla en modo dataframe
    grafico=None
    #DataFrame que se carga
    df=None

    #Recibimos la info del archivo buscado
    if (request.method=="POST" and request.FILES.get("archivo")):
        #Cargamos el archivo encontrado
        archivo=request.FILES["archivo"]

        # Leemos el archivo como texto
        contenido = archivo.read().decode("utf-8")

        # Convertimos a DataFrame de pandas (separación con coma o tabulación)
        try:
            df = pd.read_csv(StringIO(contenido))
        except:
            df = pd.read_csv(StringIO(contenido), sep="\t")
        # guardamos en sesión como JSON (IMPORTANTE PARA NO PERDER LA TABLA)
        #IMPORTANTE HACER python manage.py migrate PARA QUE FUNCIONE LA SESION (crea django_session entre otros)
        request.session["df"] = df.to_json()
        
        # Convertimos el DataFrame a HTML (con clases bootstrap)
        tabla = df.to_html(classes="table table-striped table-bordered", index=False)

    #Este condicional utiliza el DataFrame de antes para graficar
    elif request.method == "POST" and (request.POST.get("c1") and request.POST.get("c2")):
        # recuperar el dataframe desde la sesión
        if "df" in request.session:
            df = pd.read_json(request.session["df"])
            # Utilizamos una función de utils.py para graficar 2 columnas seleccionadas
            grafico = utils.graphColumns(df, request.POST.get("c1"), request.POST.get("c2"),
                                         request.POST.get("adjustOption"))
            tabla = df.to_html(classes="table table-striped table-bordered", index=False)

    return render(request,'dataAppHome.html',{'tabla':tabla,'grafico':grafico})

