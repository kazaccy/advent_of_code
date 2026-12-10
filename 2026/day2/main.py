route="roygbv"*3
data=list([line.strip()for line in open("data.txt","r")][0])
def get_furthest(cur):
    global data, route
    max_dist=0
    max_char=""
    temp_route=route[route.index(cur)+1:]
    for i in set(data):
        dist = temp_route.index(i) + 1
        if dist > max_dist:
            max_dist = dist
            max_char = i
    data.remove(max_char)
    return max_char,max_dist

q=0
cur="r"
for _ in range(len(data)):
    cur,c=get_furthest(cur)
    q+=c

print(q)