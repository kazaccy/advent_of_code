data=[line.strip()for line in open("data.txt","r")]
def find_all_squares(x, y, dist):
    global data
    count = 0
    if x+dist>=len(data) or y+dist>=len(data[0]):
        return count
    for i in range(dist):
        if (data[x][y+i]=="#" and data[x+i][y+dist]=="#" and data[x+dist][y+dist-i]=="#" and data[x+dist-i][y]=="#"):count+=1
    return count
final_count=0
for x in range(len(data)):
    for y in range(len(data)):
        for index in range(len(data)):
            final_count+=find_all_squares(x,y,index)
print(final_count)