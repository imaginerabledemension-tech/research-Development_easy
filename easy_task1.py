def Transpose(A):
    r,c=A.shape
    type(r)
    AT=np.zeros((c,r))
    for i in range(r):
       for j in range(c):
           AT[i][j]=A[j][i]
    return AT
def Multiplication(A,B):
    r,c = A.shape
    R,C = B.shape
    AB=np.zeros((r,C))
    for i in range(r):
        for j in range(C):
            for k in range(R):
                AB[i][j]+=A[i][k]*B[k][j]
    return AB
def Determinant(A):
    det = A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][1])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
    return det
    

#_main_

import numpy as np    

A = np.array([[1, 0, 2],[1, 1, 0],[0, 0, 2]])
B = np.array([[1, 0 ,3],[4 ,5 ,0],[0, 8, 9]])

print(" Matrix A:-")
print(A)
print(" Matrix B:-")
print(B,"\n")
print(" Transpose of Matrix A:-")
print(Transpose(A))
print(" Transpose of Matrix B =")
print(Transpose(B),"\n")
print(" Multiplication of Matrix A & B =")
print(Multiplication(A,B))
print(" Multiplication of Matrix B & A =")
print(Multiplication(B,A),"\n")
print(" Determinent of Matrix A =",Determinant(A))
print(" Determinent of Matrix B =",Determinant(B),"\n")

input("press enter to exit")




