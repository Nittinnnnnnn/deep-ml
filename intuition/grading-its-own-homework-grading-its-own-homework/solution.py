import numpy as np 
def honest_score(predictions, answers, trained_on):
    mask=trained_on==0
    if not np.any(mask):
        return float("nan")
    return np.mean(predictions[mask]==answers[mask])
pass
