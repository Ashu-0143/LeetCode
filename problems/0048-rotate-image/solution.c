void rotate(int** matrix, int matrixSize, int* matrixColSize) {
    int temp;
    *matrixColSize = matrixSize;
    for (int i = 0; i < matrixSize; i++) {
        for (int j = i + 1; j < matrixSize; j++) {
            temp = matrix[i][j];
            matrix[i][j] = matrix[j][i];
            matrix[j][i] = temp;
        }
        for (int k = 0; k < (matrixSize - k - 1); k++) {
            temp = matrix[i][k];
            matrix[i][k] = matrix[i][matrixSize - k - 1];
            matrix[i][matrixSize - k - 1] = temp;
        }
    }
}
