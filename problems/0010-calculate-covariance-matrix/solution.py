def transpose(matrix: list[list[float]]) -> list[list[float]]:
    transposed: list[list[float]] = [list(col) for col in zip(*matrix)]
    return transposed

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])

    if(cols_a != rows_b):
        return -1
    
    c = [[0]*cols_b for _ in range(rows_a)]

    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(rows_b):
                c[i][j] += b[k][j]*a[i][k]
    
    return c

def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    mean = []
    vectors = transpose(vectors)
    N, D = len(vectors), len(vectors[0])
    for j in range(D):
        s = 0
        for i in range(N):
            s+=vectors[i][j]
        s/=N
        mean.append(s)
    
    # for i in range(N):
    #     for j in range(D):
    #         vectors[i][j]-=mean[j]
    centered = [
        [vectors[i][j] - mean[j] for j in range(D)]
        for i in range(N)
    ]

    cov = matrixmul(transpose(centered), centered)
    cov = [[x / (N-1) for x in row] for row in cov]
    return cov