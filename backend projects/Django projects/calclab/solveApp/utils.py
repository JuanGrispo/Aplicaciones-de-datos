import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from scipy.integrate import solve_ivp


#Resolve 1-var EDO
def resolveEDO(expression,x0,y0,x_data):
    x=sp.symbols('x')
    y=sp.Function('y')(x)

    #Si es posible hallar la solución exacta,, la calcula
    #Si no es posible, utiliza un método de Runge-Kutta para aproximar
    try:
        #Ecuación EDO
        edo = sp.Eq(sp.Derivative(y, x), expression)
        #Solución
        sol = sp.dsolve(edo, ics={y.subs(x, x0): y0})
        #sol = sp.dsolve(edo, y)

        """
        # Si dsolve devuelve lista, se toma el primer elemento
        if isinstance(sol, list):
            sol = sol[0]
        """
        print(sol.rhs)

        #Expresión simbólica
        y_expr = sol.rhs
        #Conversión a función de python
        y_func = sp.lambdify(x, y_expr, "numpy")
        #Evaluación en datos
        y_sol = y_func(x_data)

        message = "This equation has an exact solution." #Mensaje de confirmación

        return message, y_sol, y_expr
    except Exception as e:
        # Método numérico Runge-Kutta
        #Conversión de expresión a función de python

        try:
            #Conversión de expresión a función de python
            f_num = sp.lambdify((x, y), expression, modules=["numpy"])
            sol = solve_ivp(lambda t, Y: f_num(float(t), float(Y)), (x_data[0], x_data[-1]), [y0], t_eval=x_data)

            #Resolución numérica
            sol = solve_ivp(lambda t, Y: f_num(t, Y),
                            (x_data[0], x_data[-1]), [y0],
                            method='RK45', t_eval=x_data)

            #Confirmación de solución
            message = "This equation hasn't an elemental solution."
            message2 = "Numerical method used here is Runge-Kutta order 4."
            return message, sol.y[0], message2

        #Esto es por si fallan ambos métodos
        except Exception as e2:
            return f"Numeric solver also failed: {e2}", None, None






"""FALTA LA PARTE DE SISTEMA EDO"""