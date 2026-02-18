from django.shortcuts import render

import numpy as np
import io, base64
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from . import utils

# Create your views here.
def showSolveIndex(request):
    return render(request,'solveAppHome.html')

#Vista para resolver ecuaciones diferenciales
def showSolveEDO(request):
    grafico=None
    equation=None
    response=None
    solution=None
    x=sp.symbols('x')
    y=sp.Function('y')(x)

    if (request.method=='POST'):

        try:


            equation=request.POST.get('equation')

            x0_str = request.POST.get('x0', '0')  # default 0
            y0_str = request.POST.get('y0', '0')
            xi_str = request.POST.get('xi', '0')
            xf_str = request.POST.get('xf', '1')  # por ejemplo

            x0 = float(x0_str)
            y0 = float(y0_str)
            xi = float(xi_str)
            xf = float(xf_str)

            #Esto permite que todas las "y" escritas, sean y(x) para resolver EDO
            equation_symbols=sp.sympify(equation, locals={'y':y})

            x_data=np.linspace(xi,xf,1000)
            
            message,solution_array,solution_expr=utils.resolveEDO(equation_symbols,
                                                                  x0,y0,x_data)
            
            #Mensajes con la solución como expresión (si hay), y un mensaje de confirmación
            response=message
            solution=solution_expr


            plt.figure(figsize=(6,6))
            plt.plot(x_data,solution_array,color='blue',label='Solution y(x)')
            plt.xlabel('x')
            plt.ylabel('y')
            plt.xlim(xi,xf)
            plt.grid()
            plt.legend()
            # Guardar imagen en memoria
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            image_png = buf.getvalue()
            buf.close()
            #La variable "grafico" es un png con el gráfico de la solución
            grafico = base64.b64encode(image_png).decode('utf-8')
            plt.close()

            

            print("Solución encontrada")
        except Exception as e:
            grafico=None
            response=f'Error: {e}'
            print(f"Error: {e}")



    return render(request,'solveEDO.html',{'equation':equation,'response':response,
                                           'solution':solution,'grafico':grafico})




#Vista para resolver sistemas de ecuaciones diferenciales
def showSolveEDOSystem(request):
    return render(request,'solveEDOSystem.html')

