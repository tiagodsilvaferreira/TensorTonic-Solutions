from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    stat_values = {}
    stat_values["mean"] = np.mean(x)
    stat_values["median"] = np.median(x)

    


    values_int_list = {}
    for x_value in x:
        if str(x_value) in values_int_list.keys():
            values_int_list[str(x_value)] += 1
        else:
            values_int_list[str(x_value)] = 1
    
    
    if np.array(list(values_int_list.values())).max() == 1:
        stat_values["mode"] = np.min(x)
    
    else:
       stat_values["mode"] = float(list(values_int_list.keys())[np.argmax(np.array(list(values_int_list.values())))])
   
    return stat_values