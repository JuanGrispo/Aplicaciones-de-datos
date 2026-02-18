import sympy as sp


#Funciones para utilizar en la vista
def f_operation(expression,Type,xi,xf):
    x=sp.symbols('x')
    n=10 #número de términos de serie de Fourier

    options=['integrate','diff','Sfourier','none']
    foptions=[sp.integrate(expression,x),sp.diff(expression,x),
        sp.fourier_series(expression,(x,xi,xf)).truncate(n),0]
    
    for i in range(len(options)):
        if (options[i]==Type):
            return foptions[i]
