#TODO: COMPLETAR
from sympy.parsing.sympy_parser import parse_expr
import sympy as sp
import numpy as np
from scipy.interpolate import lagrange #Lagrange interpolation
from scipy.optimize import newton # Newton-Raphson method for numeric root
from scipy.signal import find_peaks #To find peaks in FFT
import matplotlib.pyplot as plt
import io
import base64
from django.core.files.base import ContentFile

#ppal graph function
def graph_function(formula,xinf,xsup,yinf,ysup,results_dict,graph):

    try:
        f=parse_expr(formula) #string to sympy expression

        x=sp.symbols('x')

        #x and f values
        x_values=np.linspace(xinf,xsup,1000)
        #f_values=[float(f.subs(x,val)) for val in x_values]
        f_values=sp.lambdify(x,f,"numpy")(x_values) #faster than subs

        plt.figure(figsize=(8,6))
        plt.clf() #clear previous graph
        plt.plot(x_values,f_values,label='f(x)') #original function
        if results_dict['max']:
            plt.plot(results_dict['max'],[float(f.subs(x,val)) for val in results_dict['max']], 'ro', label='Máximos') #max points
        if results_dict['min']:
            plt.plot(results_dict['min'],[float(f.subs(x,val)) for val in results_dict['min']], 'go', label='Mínimos') #min points
        if results_dict['roots']:
            plt.plot(results_dict['roots'],[0]*len(results_dict['roots']), 'kx', label='Raíces') #roots points
        if results_dict.get("diff"): #if string is not empty
            df=parse_expr(results_dict['diff']) #derivative expression
            df_values=sp.lambdify(x,df,"numpy")(x_values) #derivative values
            plt.plot(x_values,df_values, label="f'(x): "+results_dict['diff']) #derivative
        if results_dict.get("int"): #if string is not empty
            int_f=parse_expr(results_dict['int']) #integral expression
            int_values=sp.lambdify(x,int_f,"numpy")(x_values) #integral values
            plt.plot(x_values,int_values, label="∫f(x)dx: "+results_dict['int']) #integral
        plt.title('Function Graph')
        plt.xlabel('x')
        plt.ylabel('f(x)')
        plt.xlim(xinf,xsup)
        plt.ylim(yinf,ysup)
        plt.legend()
        plt.grid()

        #Convert to image base64 to save in model
        buf=io.BytesIO()
        plt.savefig(buf, format='png')
        plt.close()
        buf.seek(0)
        image_base64=base64.b64encode(buf.getvalue()).decode('utf-8')
        graph=image_base64

        return graph
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return None
    


#auxiliar graph function for numerical methods
def graph_function_aux(formula,xinf,xsup,yinf,ysup,results_dict,graph_aux):
    
    try:
        f=parse_expr(formula) #string to sympy expression

        x=sp.symbols('x')

        #x and f values
        n=1000
        x_values=np.linspace(xinf,xsup,n)
        f_values=sp.lambdify(x,f,"numpy")(x_values) #f(x) values

        plt.figure(figsize=(12,5))
        plt.clf() #clear previous graph
        plt.subplot(2,1,1)
        plt.xlabel('frecuencia (Hz)')
        plt.ylabel('F(frecuencia)')
        plt.xlim(0, np.max(results_dict.get('fft_freq', [0]))) #limit x axis to max frequency
        if len(results_dict.get('fft', [])) > 0: #only if FFT was calculated
            plt.plot(results_dict['fft_freq'], results_dict['fft'], label='FFT')
            for peak_freq in results_dict.get('fft_max_freq', []):
                plt.axvline(x=peak_freq, color='r', linestyle='--', label=f'Pico en {peak_freq:.2f} Hz')
            plt.title('Fast Fourier Transform')
        plt.legend()
        plt.grid()

        plt.subplot(2,1,2)
        plt.xlabel('x')
        plt.ylabel('f(x)')
        if len(results_dict.get('lagr', [])) > 0:
            x_values = np.linspace(float(xinf), float(xsup), len(results_dict['lagr']))
            plt.plot(x_values,f_values, label='f(x)') #original function
            plt.plot(x_values, results_dict['lagr'], label='Lagrange', color='orange')
            plt.title('Interpolación de Lagrange')
        plt.grid()
        plt.legend()

        plt.tight_layout()

        #Convert to image base64 to save in model
        buf=io.BytesIO()
        plt.savefig(buf, format='png')
        plt.close()
        buf.seek(0)
        image_base64=base64.b64encode(buf.getvalue()).decode('utf-8')
        graph_aux=image_base64

        return graph_aux
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return None
    











#function to get max and min values of a f(x)
def get_max_min(formula,xinf,xsup,results_dict):

    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    #derivative
    f_prime=sp.diff(f,x)
    #critical points
    interval = sp.Interval(xinf, xsup)
    critical_points=sp.solveset(f_prime, x, domain=interval)
    #max or min values
    max_list=[]
    min_list=[]
    for p in critical_points:
        if p.is_real and xinf<=p<=xsup: #inside x limits of graph
            f_double_prime=sp.diff(f_prime,x).subs(x,p)
            if f_double_prime<0:
                max_list.append(float(p))
            elif f_double_prime>0:
                min_list.append(float(p))
            else:
                continue #inflection point, ignore
    
    results_dict['max']=max_list
    results_dict['min']=min_list

    return results_dict

#function to get roots of a f(x)
def get_roots(formula,xinf,xsup,results_dict):

    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    interval = sp.Interval(xinf, xsup)
    roots=sp.solveset(f, x, domain=interval)

    results_dict['roots']=[float(r) for r in roots if r.is_real and xinf<=r<=xsup]

    return results_dict

#function to get derivative of a f(x)
def get_derivative(formula,xinf,xsup,results_dict):

    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    f_prime=sp.diff(f,x)

    results_dict['diff']=str(f_prime)

    return results_dict

#function to get integral of a f(x)
def get_integral(formula,xinf,xsup,results_dict):
    
    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    f_int=sp.integrate(f,x)

    results_dict['int']=str(f_int)

    return results_dict

#fft function
def get_fft(formula,xinf,xsup,results_dict):

    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    #Generate x values and evaluate f(x) for FFT
    x_values=np.linspace(xinf,xsup,1000)
    f_values=[float(f.subs(x,val)) for val in x_values]

    #Apply FFT
    fft_result=np.abs(np.fft.fft(f_values))
    fft_freq=np.fft.fftfreq(len(f_values), d=(xsup-xinf)/1000)

    #Find ppal peaks in FFT
    peaks, _ = find_peaks(fft_result)

    results_dict['fft']=fft_result.tolist()
    results_dict['fft_freq']=fft_freq.tolist()
    results_dict['fft_max_freq']=fft_freq[peaks].tolist()

    return results_dict

#interpolation lagrange function with max error of 10^-3
def get_interpolation_lagrange(formula,xinf,xsup,results_dict):

    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    error_max=10**(-3)
    npoints=3 #starts with 3 points for interpolation
    n=1000 #number of points to evaluate

    #Generate x values and evaluate f(x) for interpolation
    x_values=np.linspace(xinf,xsup,npoints)
    x_values_dense=np.linspace(xinf,xsup,n) #dense x values
    f_values=[float(f.subs(x,val)) for val in x_values]

    lagr_poly=lagrange(x_values,f_values)(x_values_dense)
    error=np.max(np.abs([float(f.subs(x,val)) for val in x_values_dense] - lagr_poly))

    while (error>error_max and npoints<10):
        npoints+=1 #increase points
        x_values=np.linspace(xinf,xsup,npoints)
        f_values=[float(f.subs(x,val)) for val in x_values]
        lagr_poly=lagrange(x_values,f_values)(x_values_dense)
        error=np.max(np.abs([float(f.subs(x,val)) for val in x_values_dense] - lagr_poly)) #new error (must be less than error_max)

    results_dict['lagr']=lagr_poly.tolist()
    results_dict['lagr_points']=f"Interpolación de Lagrange con {npoints} puntos y error máximo {error:.2e}"

    return results_dict














#Limit function
def get_limit(formula,xinf,xsup,results_dict,xlim):
    
    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    if xlim=='-inf':
        limit=sp.limit(f,x,-sp.oo)
    elif xlim=='inf':
        limit=sp.limit(f,x,sp.oo)
    else:
        try:
            xlim_val=float(xlim)
            limit=sp.limit(f,x,xlim_val)
        except ValueError:
            print(f"Invalid limit value: {xlim}")
            return results_dict

    results_dict['limit']=str(limit)

    return results_dict

#Numeric root function (Newton-Raphson method)
def get_numeric_root(formula,xinf,xsup,results_dict,x_numeric_root):
    
    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    f_prime=sp.diff(f,x)

    #Convert to numerical functions for root finding
    f_num=sp.lambdify(x,f,"numpy")
    f_prime_num=sp.lambdify(x,f_prime,"numpy")

    try:
        root=newton(f_num, x_numeric_root, f_prime_num, tol=1e-3, maxiter=100)
        if xinf<=root<=xsup:
            results_dict['x_nroot']=x_numeric_root
            results_dict['nroot']=root
        else:
            print(f"Numeric root {root} is out of bounds [{xinf}, {xsup}]")
    except Exception as e:
        print(f"Error finding numeric root: {e}")

    return results_dict


#Numeric integration function (trapezoidal rule)
def get_numeric_integration(formula,xinf,xsup,results_dict,xinf_integrate,xsup_integrate):
    
    try:
        f=parse_expr(formula) #string to sympy expression
    except Exception as e:
        print(f"Error parsing formula: {e}")
        return results_dict
    x=sp.symbols('x')

    f_num=sp.lambdify(x,f,"numpy")

    n=1000
    x_values=np.linspace(xinf_integrate,xsup_integrate,n)
    f_values=f_num(x_values)

    integral=np.trapz(f_values, x_values) #trapezoidal rule

    results_dict['x_nint_inf']=xinf_integrate
    results_dict['x_nint_sup']=xsup_integrate
    results_dict['nint']=integral

    return results_dict



#Function to convert base64 string to Django image file
def base64_to_image_file(base64_string, filename_prefix="graph"):
    if not base64_string:
        return None
    try:
        # Si la cadena incluye el encabezado 'data:image/png;base64,', lo removemos
        if "base64," in base64_string:
            format, imgstr = base64_string.split('base64,')
        else:
            imgstr = base64_string
            
        # Decodificar los bytes string
        data = base64.b64decode(imgstr)
        # Crear un archivo virtual en memoria listo para Django
        return ContentFile(data, name=f"{filename_prefix}_{int(time.time())}.png")
    except Exception as e:
        print(f"Error convirtiendo imagen: {e}")
        return None