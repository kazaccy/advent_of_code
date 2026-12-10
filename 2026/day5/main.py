
data = dict(enumerate(open("day5/data.txt").read().strip().split(), 1))
def calculate(line):
    initial_value="0"
    instructions=line[1:-1].split("][")
    for instruction in instructions:
        if "*"in instruction:
            initial_value=str(eval(f'{initial_value}{instruction}'))

        elif "/"in instruction:
            initial_value=str(eval(f'{initial_value}/{instruction}'))

        elif "->"in instruction:
            a,b=instruction.split("->")
            initial_value=initial_value.replace(a,b)

        elif instruction=="oct":
            initial_value=str(int(oct(int(initial_value))[2:]))

        elif instruction=="bksp":
            if len(initial_value)==1:initial_value="0"
            else:initial_value=initial_value[:-1]

        else:
            if initial_value=="0":
                initial_value=instruction
            else:
                initial_value+=instruction
    
    return initial_value

numbers=["0"]
for i in range(1,1000):
    q=str(i).replace("0","")
    tocalc=""
    for j in q:
        tocalc+=data[int(j)]
    numbers.append(calculate(tocalc))
print(sum(int(num)for num in list(set(numbers))))