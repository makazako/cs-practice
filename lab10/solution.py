import numpy as np

def make_table(rows, columns):
    return np.arange(rows*columns).reshape((rows, columns)).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return [
        row[column_start:column_stop]
        for row in matrix[row_start:row_stop]
    ]
m = make_table(4,2)

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    for i in range(row_start, row_stop):
        for j in range(column_start, column_stop):
            matrix[i][j] = value
    return matrix


def matrix_vector_product(matrix, vector):
    return (np.array(matrix) @ np.array(vector)).tolist()



def matrix_multiply(left, right):
    return (np.array(left) * np.array(right)).tolist()

def matrix_multiply1(left, right):
    return (np.array(left) @ np.array(right)).tolist()

print(matrix_multiply(m, np.array([[1, 2], [3, 4], [5, 6], [7, 8]]).tolist()))
print(matrix_multiply1(m, np.array([[1, 2], [3, 4], [5, 6], [7, 8]]).tolist()))
def transpose_matrix(matrix):
    return (np.array(matrix).T).tolist()

def solve_system(matrix, vector):
    return (np.linalg.solve(np.array(matrix), np.array(vector))).tolist()

def tensor_channel_mean(tensor):
    return (np.mean(np.array(tensor), axis=-1)).tolist()

def point_distance(first, second):
    return (np.linalg.norm(np.array(first) - np.array(second))).tolist()
 
print(tensor_channel_mean(np.random.rand(4, 4, 3)))