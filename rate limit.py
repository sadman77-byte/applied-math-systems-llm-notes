# Token Bucket: 5 requests per minute
# Hacker tries 1000/sec -> Blocked
MAX_REQ = 5
user_requests = 100
if user_requests > MAX_REQ:
    print("Blocked: Rate Limit Exceeded")
else:
    print("Allowed")
