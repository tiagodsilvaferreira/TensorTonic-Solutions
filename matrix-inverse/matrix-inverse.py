import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    A = np.array(A)
    ny, nx = np.shape(A)

    A = np.array(A)
    ny, nx = np.shape(A)


    if ny == 1:
        return 1/A

    else:

        augmented_matrix = np.concatenate((A, np.eye(nx)), axis=1)

        for i in range(nx):
            
            pivot = augmented_matrix[i,i]

            if pivot == 0:

                return None


            augmented_matrix[i,:] /= pivot

            for j in range(i + 1, nx):

                

                element_below = augmented_matrix[j, i]


                augmented_matrix[j, :] += -element_below*augmented_matrix[i,:]

            for j in range(0, i):
                element_above = augmented_matrix[j, i]
                
                augmented_matrix[j, :] += -element_above*augmented_matrix[i,:]

        return augmented_matrix[:,nx:]

    
