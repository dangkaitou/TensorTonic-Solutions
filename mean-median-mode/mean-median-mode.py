from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = float(np.mean(x))
    median = float(np.median(x))

    cnt = Counter(x)
    mode = float(cnt.most_common(1)[0][0])
    
    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }    