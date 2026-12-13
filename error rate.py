# 99/100 vs 10/10 - Same 99%? No.
# 99/100: Error = 1/100 = 1%
# 10/10: Error = 0/10 = 0% but sample too small
print(f"99/100 Error Rate: {1/100*100}%")
print(f"10/10 Error Rate: {0/10*100}% but n=10 is unreliable")
# Wilson Interval proves 99/100 is better
