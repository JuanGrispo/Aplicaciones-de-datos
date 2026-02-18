from django.shortcuts import render
from . import utils

from io import StringIO #Esto para convertir el texto en un file txt
import numpy as np

# Create your views here.
def showMatrixIndex(request):

    #Resultados
    r=""""""
    ra=""""""
    respa=""""""

    if (request.method=="POST"):


        #Opciones elegidas
        optAB=request.POST.get("OpAB")
        optA=request.POST.get("OpA")
        optespA=request.POST.get("OpEspA")
        #Parámetros escogidos
        potA=int(request.POST.get("expA") or "1")

        try:
            Afile=np.loadtxt(StringIO(request.POST.get("A")))
            Bfile=np.loadtxt(StringIO(request.POST.get("B")))

            if (optAB!=None):
                try:
                    resp=utils.OperationsAB(Afile,Bfile,optAB)
                    for i in range(resp.shape[0]):
                        r+="""|"""
                        for j in range(resp.shape[1]):
                            r+=f'{resp[i,j]} '
                        r+="""|\n"""
                except Exception as e:
                    r=str(e)
            if (optA!=None):
                try:
                    resp=utils.OperationsA(Afile,optA,potA)
                    if (optA=="Adet"): #El determinante es un escalar, no matriz
                        ra=str(resp)
                    else:
                        for i in range(resp.shape[0]):
                            ra+="""|"""
                            for j in range(resp.shape[1]):
                                ra+=f'{resp[i,j]} '
                            ra+="""|\n"""
                except Exception as e:
                    ra=str(e) #Muestro el error si no se pudo hacer la operación
            if (optespA!=None):
                try:

                    if optespA=="Aeig":
                        respa=utils.OperationsEspAEig(Afile)
                except Exception as e:
                    respa=str(e)



        except Exception as e:
            r="Matrix A or B syntax error"
        

    return render(request,'matrixAppHome.html',{'RAB':r,'RA':ra,'RespA':respa,
        'A_val': request.POST.get("A", ""), #Esto es para que no se pierda lo escrito antes de presionar el botón de "submit"
        'B_val': request.POST.get("B", ""),
        'potA_val': request.POST.get("expA", ""),
        'optAB_val': request.POST.get("OpAB", ""),
        'optA_val': request.POST.get("OpA", ""),
        'optespA_val': request.POST.get("OpEspA", "")})








"""SE DEBEN CORREGIR Y AGREGAR COSAS PARA MEJORAR LA APP"""