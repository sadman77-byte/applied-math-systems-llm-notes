import numpy as np
lat = [100,110,120,130,140,150,200,500,1000]
print(f"p50: {np.percentile(lat, 50)}")
print(f"p95: {np.percentile(lat, 95)}")
print(f"p99: {np.percentile(lat, 99)}")
# p99 jumps = DDoS signal
