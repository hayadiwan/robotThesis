import numpy as np

# get raw matrix values from csv file
# return the matrix as array
def weights(name):
	data = np.genfromtxt(name, delimiter=' ')
	return data

# convert values from the original matrix to canvas ratio
def convert(matrix):
	max_val = max(matrix.flatten())*1.1
	for i in range(len(matrix)):
		for j in range(len(matrix[i])):
			matrix[i][j] = ((matrix[i][j]*3)/max_val)/5

	return matrix


def symmetrize(matrix):
	return matrix + matrix.transpose()

def matrix(name):
	matrix = symmetrize(convert(weights(name)))
#	print(matrix)
	return matrix


# print(matrix('square_matrix.csv')) 
# print(matrix('triangle_matrix.csv'))