import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import io, base64
from scipy.optimize import curve_fit

#Diccionario con todas las funciones de ajuste por cuadrados mínimos
adjustDict={
    'lineal':lambda x,a,b: a*x + b,
    'quadratic':lambda x,a,b,c: a*x**2 + b*x + c,
    'logaritmic':lambda x,a,b: a*np.log(x) + b,
    'exponential':lambda x,a,b: np.exp(a*x) + b,
    'power':lambda x,a,b: a*(x**b),
    'powerdesp':lambda x,a,b,c: a*((x-c)**b),
    'gompertz':lambda x,a,b,c: a * np.exp(-b * np.exp(-c*x)),
    'sigmoid':lambda x,a,b,c: a / (1 + np.exp(-b(x - c))),
    'invquad':lambda x,a,b,c: a/(x**2) + b/x + c
}


#Función para obtener un gráfico a partir de dos columnas
def graphColumns(df,col1,col2,adjust):
    try:
        c1=np.array(df[col1])
        c2=np.array(df[col2])


        # Graficar
        plt.figure(figsize=(6,6))
        plt.scatter(c1,c2)

        #Verificamos si seleccionamos una opción de ajuste por mínimos cuadrados
        if (adjust in adjustDict):
            par,cov=curve_fit(adjustDict[adjust],c1,c2)
            xa=np.linspace(c1[0],c1[-1],1000)
            ya=adjustDict[adjust](xa,*par)
            legend=""""""
            list_par=['a','b','c']
            for i in range(len(par)):
                legend+=f'par{list_par[i]}= {par[i]} +- {np.sqrt(np.diag(cov)[i])}\n'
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
        return e