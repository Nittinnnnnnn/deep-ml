import numpy as np

def rescale(known, listings):
    mean = np.mean(known, axis=0)
    std = np.std(known, axis=0)

    std[std == 0] = 1

    known = (known - mean) / std
    listings = (listings - mean) / std

    return known, listings