indexes={}
for line in  open("day1_data.txt", "r"):
    lines = int(line.strip())
    if lines not in indexes:
        indexes[lines] = 1
    else:
        indexes[lines] += 1
q=1
for i in sorted(indexes, key=indexes.get)[:3]:
    q*=i
print(q)