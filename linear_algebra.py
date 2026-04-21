import numpy as np

A = np.array([[1, 2], [3, 4]])

print("Matrix:\n", A)

# Determinant
det = np.linalg.det(A)
print("Determinant:", det)

# Inverse
if det != 0:
    print("Inverse:\n", np.linalg.inv(A))
else:
    print("Inverse not possible")

# Transpose
print("Transpose:\n", A.T)

# Multiplication
print("A * A:\n", np.dot(A, A))

# Eigenvalues
vals, vecs = np.linalg.eig(A)
print("Eigenvalues:", vals)