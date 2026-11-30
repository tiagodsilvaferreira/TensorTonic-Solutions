import numpy as np

def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here


    output = []

    targets = np.array(targets)

    dict = {}

    for i, element in enumerate(categories):

        if element in dict.keys():
            dict[element].append(i)
        else:
            dict[element] = [i]

    for i, element in enumerate(categories):

        output.append(np.mean(targets[dict[element]]))

    return output

    
            
    