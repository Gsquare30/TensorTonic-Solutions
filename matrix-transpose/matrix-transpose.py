import numpy as np

def matrix_transpose(A):
    rows = len(A)
    cols = len(A[0])

    T=np.zeros((cols,rows))

    for i in  range (rows):
        for j in range (cols):
            T[j][i]=A[i][j]
    return T
            
    # Write code here
    pass
