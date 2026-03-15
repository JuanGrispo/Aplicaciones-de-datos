#Aquí van todas las funciones auxiliares que se necesiten para la app

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import io, base64
from scipy.optimize import curve_fit
import seaborn as sns

#Diccionario con todas las funciones de ajuste por cuadrados mínimos
adjustDict={
    'lineal':lambda x,a,b: a*x + b,
    'quadratic':lambda x,a,b,c: a*x**2 + b*x + c,
    'logaritmic':lambda x,a,b: a*np.log(x) + b,
    'exponential':lambda x,a,b: np.exp(a*x) + b,
    'power':lambda x,a,b: a*(x**b),
    'powerdesp':lambda x,a,b,c: a*((x-c)**b),
    'gompertz':lambda x,a,b,c: a * np.exp(-b * np.exp(-c*x)),
    'sigmoid':lambda x,a,b,c: a / (1 + np.exp(-b*(x - c))),
    'invquad':lambda x,a,b,c: a/(x**2) + b/x + c
}


#Función para obtener un gráfico a partir de dos columnas
#Este gráfico tendrá incluido el ajuste por mínimos cuadrados
def graphColumns(df,col1,col2,adjust):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')

        c1=np.array(df[col1])
        c2=np.array(df[col2])


        # Graficar
        plt.figure(figsize=(6,6))
        plt.scatter(c1,c2)

        #Verificamos si seleccionamos una opción de ajuste por mínimos cuadrados
        if (adjust in adjustDict):
            #NOTA: el maxfeev=10000 es para evitar que la función curve_fit no converja y tire un error
            par,cov=curve_fit(adjustDict[adjust],c1,c2,maxfev=10000)
            xa=np.linspace(c1[0],c1[-1],1000)
            ya=adjustDict[adjust](xa,*par)
            legend=""""""
            list_par=['a','b','c']
            for i in range(len(par)):
                legend+=f'{list_par[i]}= {par[i]} +- {np.sqrt(np.diag(cov)[i])}\n'
            plt.plot(xa,ya,color='green',label=legend)

        plt.title(f"Graph from 2 columns of Data")
        plt.xlabel(col1)
        plt.ylabel(col2)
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

        return grafico
    except Exception as e:
        print("Error: ",e)
        return None
    


#Función para mostrar un texto con las estadísticas de una columna
def showStats(df,col):
    try:
        c=np.array(df[col])
        stats_column=f"""Stats for column {col}:\n
        Mean: {np.mean(c)}\n
        Median: {np.median(c)}\n
        Std: {np.std(c)}\n"""
        return stats_column
    except Exception as e:
        return None

#Función para mostrar un gráfico estadístico de una columna
def showStatsGraph(df,col,type_graph):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')

        c=np.array(df[col])
        plt.figure(figsize=(6,6))
        if type_graph=='hist':
            plt.hist(c,bins=7,color='blue',alpha=0.7)
            plt.title(f"Histogram of column {col}")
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
        elif type_graph=='box':
            plt.boxplot(c,vert=True)
            plt.title(f"Boxplot of column {col}")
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
        else:
            return None
    except Exception as e:
        return None


#Función para mostrar un gráfico matricial de dos columnas
def graphMatrix(df,col1,col2,matrix_type):
    try:
        #Cerramos todos los graficos involucrados para evitar problemas de memoria
        plt.clf()
        plt.close('all')

        sns.set_theme() #Establecer el tema de Seaborn para mejorar la apariencia del gráfico

        c1=np.array(df[col1])
        c2=np.array(df[col2])


        # Graficar
        plt.figure(figsize=(6,6))

        #Verificamos la opción de gráfico matricial seleccionado
        if matrix_type=='corr':
            #Crear o cargar tu DataFrame
            data = {'col1': c1, 'col2':c2}
            dfdata = pd.DataFrame(data)

            #Calcular la matriz de correlación
            corr_matrix = dfdata.corr()

            #Crear el mapa de calor (heatmap)
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
            plt.title('Matriz de Correlación')

        elif matrix_type=='heat':
            matrix=[c1,c2]
            #Crear el mapa de calor (heatmap)
            sns.heatmap(matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
            plt.title('Mapa de Calor')

        plt.xlabel(col1)
        plt.ylabel(col2)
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
        return None




#Función para limpiar los datos del csv
def cleanData(df,remove_duplicates,drop_na,na_value):
    try:
        if remove_duplicates=="1":
            df=df.drop_duplicates()
        if drop_na=="1":
            df=df.dropna()
        if na_value:
            df=df.fillna(na_value)
        return df
    except Exception as e:
        return df