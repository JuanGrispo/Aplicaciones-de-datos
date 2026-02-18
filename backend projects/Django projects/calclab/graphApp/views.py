from django.shortcuts import render
from django.http import JsonResponse
from . import utils #Funciones auxiliares para la vista


#Necesario para graficar
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use('Agg')  # 👈 forzar backend sin GUI (para que no use Tkinter)
#para abrir ventanas que no existen, en cambio renderiza en memoria, ideal para web
import matplotlib.pyplot as plt
import io, base64, urllib






#Vista para mostrar la aplicación
def showGraphIndex(request):

    grafico = None #Variable que va a almacenar el grafico en formato png
    grafico2=None #Variable que almacena el gráfico auxiliar

    if request.method == "POST":
        #Obtenemos la expresión escrita en el input (name="funcion")
        expresion = request.POST.get("funcion")
        #Obtenemos el tipo de operación sobre esa función
        Type = request.POST.get("add_functions")
        #Obtenemos los límites xi y xf del gráfico
        xi = float(request.POST.get("xi"))
        xf = float(request.POST.get("xf"))

        x = sp.symbols('x')
        
        try:
            #Convertimos esa expresión string en una expresión de sympy
            funcion = sp.sympify(expresion)
            #Defino la segunda función (auxiliar)
            funcion2 =utils.f_operation(funcion,Type,xi,xf)

            # Convertir a función numérica evaluable
            f = sp.lambdify(x, funcion, 'numpy')
            f2=sp.lambdify(x,funcion2,'numpy')

            # Crear datos numéricos
            x_vals = np.linspace(xi, xf, 1000)
            y_vals = f(x_vals)
            y_vals2=f2(x_vals)

            # Graficar
            plt.figure(figsize=(6,6))
            #Subplot 1
            plt.plot(x_vals, y_vals) #Función original

            plt.title(f"f(x) = {expresion}")
            plt.xlabel("x")
            plt.ylabel("f(x)")
            plt.grid(True)

            # Guardar imagen en memoria
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            image_png = buf.getvalue()
            buf.close()
            #La variable "grafico" es un png con el gráfico de la función
            grafico = base64.b64encode(image_png).decode('utf-8')
            plt.close()


            #Subplot 2
            if (Type!="none"):

                plt.figure(figsize=(6,6))
                plt.plot(x_vals, y_vals2) #Función original

                plt.title(f"f(x) = {funcion2}. Type: {Type}")
                plt.xlabel("x")
                plt.ylabel("f2(x)")
                plt.grid(True)

                # Guardar imagen en memoria
                buf = io.BytesIO()
                plt.savefig(buf, format='png')
                buf.seek(0)
                image_png = buf.getvalue()
                buf.close()
                #La variable "grafico" es un png con el gráfico de la función
                grafico2 = base64.b64encode(image_png).decode('utf-8')
                plt.close()
            else:
                grafico2=None

        except Exception as e:
            grafico = None
            grafico2 =None



    #Renderizado (incluimos la variable "grafico" (una imagen png))
    return render(request,'graphAppHome.html',{"grafico": grafico, "grafico2":grafico2})





"""FALTAN AGREGAR FUNCIONES Y ARREGLAR ERRORES CON CIERTAS FUNCIONES"""