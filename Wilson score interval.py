import math

def wilson_score(success, total, z=1.96):
    """
    success = positive count (k)
    total = total trials (n)
    z = 1.96 for 95% confidence
    Returns: (lower, upper)
    """
    if total == 0:
        return (0.0, 0.0)
    
    p_hat = success / total
    denominator = 1 + (z**2 / total)
    
    centre = (p_hat + (z**2 / (2 * total))) / denominator
    margin = (z * math.sqrt((p_hat * (1 - p_hat) / total) + (z**2 / (4 * total**2)))) / denominator
    
    lower = centre - margin
    upper = centre + margin
    
    return (max(0, lower), min(1, upper))

# Example 1: 8 success out of 10 -> normal avg 80% but Wilson is lower
print(wilson_score(8, 10))   # (0.49, 0.94) approx

# Example 2: 80 success out of 100 -> more reliable
print(wilson_score(80, 100)) # (0.71, 0.86) approx

# Example 3: ICU 217 case - 1 success out of 6
print(wilson_score(1, 6))    # Your Bayes example
