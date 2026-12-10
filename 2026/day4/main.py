data="".join([line.strip() for line in open("day4/data.txt","r")])
def find_shortest_instruction(line):
    for i in range(1,len(line)):
        wzorzec=["?"]*i
        done=True
        for j in range(len(line)):
            if line[j]=="?":
                continue
            if wzorzec[j%i]=="?":
                wzorzec[j%i]=line[j]
            elif wzorzec[j%i]!=line[j]:
                done=False
        if done:
            return i
    return len(line)

print(find_shortest_instruction(data))