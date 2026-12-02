failed = {}

with open("auth.log") as f:
    for line in f:
        if "Failed password" in line:
            words = line.split()
            ip = words[-1]
            if ip in failed:
                failed[ip] += 1
            else:
                failed[ip] = 1

print(failed)

for ip, count in failed.items():
    if count >= 3:
        print("WARNING: possible brute force from", ip, "-", count, "failed attempts")

with open("report.txt", "w") as r:
    r.write("Failed login report\n")
    for ip, count in failed.items():
        r.write(ip + " - " + str(count) + " failed attempts\n")
        if count >= 3:
            r.write("  WARNING: possible brute force\n")