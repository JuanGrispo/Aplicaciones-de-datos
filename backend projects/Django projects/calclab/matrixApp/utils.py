import numpy as np

#Operations with A and B
def OperationsAB(A,B,opt):
    options=["AxB","BxA"]
    operations=[A@B,B@A]
    for i in range(len(options)):
        if (opt==options[i]):
            return operations[i]

#Operations with A
def OperationsA(A,opt,n):
    options=["At","Apot","Adet","Ainv"]
    operations=[np.transpose(A),np.linalg.matrix_power(A,n),np.linalg.det(A),
                np.linalg.inv(A)]
    for i in range(len(options)):
        if (opt==options[i]):
            return operations[i]

#Especial operations with A
#Eigenvalues and Eigenvectors
def OperationsEspAEig(A):
    lamb,v=np.linalg.eig(A)
    response=""""""
    for i in range(len(lamb)):
        response+=f"λ_{i} = {lamb[i]} ; v_{i} = {v[:,i]}\n"
    return response