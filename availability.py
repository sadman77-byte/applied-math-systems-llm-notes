# Availability 99.9% = Downtime per year
uptime = 99.9
downtime_hours = (100 - uptime)/100 * 365 * 24
print(f"Downtime: {downtime_hours} hours/year")
# Result: 8.76 hours
