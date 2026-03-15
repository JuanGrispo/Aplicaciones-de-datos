from django.shortcuts import render
from django.http import HttpResponse
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from . import utils

def show_csv_app(request):
    #Estos valores son nulos al iniciar la app
    table_data=None
    graph_data=None
    options=False
    statistics=None
    return render(request, 'app_csv.html',{"table_data":table_data,"graph":graph_data,"options":options,"stats":statistics})

#Vista para importar un csv y mostrar su contenido en el html
def import_csv(request):

    #Aca almacenamos la tabla en formato html
    table_data=None
    #Aca almacenamos el grafico en formato html
    graph_data=None
    #DataFrame que se carga
    df=None
    #Este booleano define si se muestra el grafico y las opciones para los datos
    options=True

    if request.method == "POST" and request.FILES.get("csv_file"):
        csv_file = request.FILES.get("csv_file")

        # Leemos el archivo como texto
        decoded_file = csv_file.read().decode("utf-8")

        # Convertimos a DataFrame de pandas (separación con coma o tabulación)
        try:
            df = pd.read_csv(io.StringIO(decoded_file))
        except:
            df = pd.read_csv(io.StringIO(decoded_file), sep="\t")
        # guardamos en sesión como JSON (IMPORTANTE PARA NO PERDER LA TABLA)
        #IMPORTANTE HACER python manage.py migrate PARA QUE FUNCIONE LA SESION (crea django_session entre otros)
        request.session["df"] = df.to_json()

        # Convertimos el DataFrame a HTML (con clases bootstrap)
        table_data = df.to_html(classes="table table-striped table-bordered", index=False)

    return render(request, "app_csv.html",{"table_data":table_data,"graph":graph_data,"options":options})






#Vista para mostrar el resultado de las opciones seleccionadas
def set_options(request):
    #Aca almacenamos la tabla en formato html
    table_data=None
    #Aca almacenamos el grafico en formato html
    graph_data=None
    #Este booleano define si se muestra el grafico y las opciones para los datos
    options=True

    if request.method == "POST":
        #Definimos las columnas seleccionadas en el formulario de opciones
        col1=request.POST.get("c1")
        col2=request.POST.get("c2")
        #Definimos el tipo de ajuste por minimos cuadrados
        adjust=request.POST.get("adjustOption")
        #Cargamos la sesion de antes
        df_json = request.session.get("df")


        if df_json:
            df = pd.read_json(df_json)

            table_data = df.to_html(classes="table table-striped table-bordered",index=False)

            #Utilizamos la función graphColumns para obtener el gráfico con las columnas seleccionadas y el tipo de ajuste seleccionado
            graph_data = utils.graphColumns(df, col1, col2, adjust)




    return render(request, "app_csv.html",{"table_data":table_data,"graph":graph_data,"options":options})







#Vista para mostrar el resultado de las opciones seleccionadas
def set_statistics_options(request):
    #Aca almacenamos la tabla en formato html
    table_data=None
    #Aca almacenamos el grafico en formato html
    graph_data=None
    #Este booleano define si se muestra el grafico y las opciones para los datos
    options=True
    #Este booleano define si se muestra el panel de estadísticas
    statistics=None

    if request.method == "POST":
        #Definimos las columnas seleccionadas en el formulario de opciones
        col=request.POST.get("cstats")
        #Definimos si se ha seleccionado la opción de mostrar estadísticas
        st=request.POST.get("stats_option")
        #Definimos el tipo de gráfico estadístico a mostrar
        sg=request.POST.get("stats_graph")
        #Cargamos la sesion de antes
        df_json = request.session.get("df")


        if df_json:
            df = pd.read_json(df_json)

            table_data = df.to_html(classes="table table-striped table-bordered",index=False)

            #Utilizamos la función showStats para mostrar las estadísticas de la columna seleccionada
            if st=="1": #La opción debe estar seleccionada
                statistics=utils.showStats(df,col)
            #Utilizamos la función graphStats para mostrar el gráfico estadístico seleccionado
            graph_data=utils.showStatsGraph(df,col,sg)



    return render(request, "app_csv.html",{"table_data":table_data,"graph":graph_data,"options":options,"stats":statistics})






#Vista para mostrar el gráfico matricial de dos columnas
def set_matrix_options(request):
    #Aca almacenamos la tabla en formato html
    table_data=None
    #Aca almacenamos el grafico en formato html
    graph_data=None
    #Este booleano define si se muestra el grafico y las opciones para los datos
    options=True

    if request.method == "POST":
        #Definimos las columnas seleccionadas en el formulario de opciones
        col1=request.POST.get("c1")
        col2=request.POST.get("c2")
        #Definimos el tipo de gráfico matricial a mostrar
        mg=request.POST.get("matrix_graph")
        #Cargamos la sesion de antes
        df_json = request.session.get("df")


        if df_json:
            df = pd.read_json(df_json)

            table_data = df.to_html(classes="table table-striped table-bordered",index=False)

            #Utilizamos la función graphMatrix para mostrar el gráfico matricial seleccionado
            graph_data = utils.graphMatrix(df, col1, col2, mg)




    return render(request, "app_csv.html",{"table_data":table_data,"graph":graph_data,"options":options})




#Vista para limpiar los datos del csv
def set_cleaning_options(request):
    #Aca almacenamos la tabla en formato html
    table_data=None
    #Aca almacenamos el grafico en formato html
    graph_data=None
    #Este booleano define si se muestra el grafico y las opciones para los datos
    options=True

    if request.method == "POST":
        #Definimos variables para chequear las opciones de limpieza seleccionadas
        remove_duplicates=request.POST.get("dropduplicates")
        drop_na=request.POST.get("dropna")
        na_value=request.POST.get("NAvalue")

        #Cargamos la sesion de antes
        df_json = request.session.get("df")

        if df_json:
            df = pd.read_json(df_json)

            table_data = df.to_html(classes="table table-striped table-bordered",index=False)

            #Utilizamos la función cleanData para limpiar los datos del DataFrame según las opciones seleccionadas
            df_cleaned = utils.cleanData(df, remove_duplicates, drop_na, na_value)
            #Actualizamos la sesión con el DataFrame limpio
            request.session["df"] = df_cleaned.to_json()

            #Actualizamos la tabla mostrada con el DataFrame limpio
            table_data = df_cleaned.to_html(classes="table table-striped table-bordered",index=False)
        
    return render(request, "app_csv.html",{"table_data":table_data,"graph":graph_data,"options":options})
#Vista para descargar el csv limpio
def download_csv(request):
    df_json = request.session.get("df")

    if not df_json:
        return HttpResponse("No hay datos para descargar.", status=400)

    df = pd.read_json(df_json)

    # Crear la respuesta HTTP como archivo CSV
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="cleaned_data.csv"'},
    )

    df.to_csv(response, index=False)

    return response