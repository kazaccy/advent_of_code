import sys;
sys.setrecursionlimit(20000)

data = [x[1:-1] for x in open("2026/day5/data.txt").read().strip().split()]

def calculate(initial_value,instruction):
    base_initial_value=initial_value
    if "*"in instruction:
        initial_value=str(eval(f'{initial_value}{instruction}'))

    elif "/"in instruction:
        initial_value=str(eval(f'{initial_value}/{instruction}'))
        
    elif "->"in instruction:
        a,b=instruction.split("->")
        initial_value = str(int(initial_value.replace(a, b)))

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
    
    return initial_value if len(initial_value)<=4 else base_initial_value

numbers = {"0"}
queue = ["0"]

while queue:
    curr = queue.pop()
    for inst in data:
        val = calculate(curr, inst)
        if val not in numbers:
            numbers.add(val)
            queue.append(val)
print(sum(map(int,numbers)))



# RIP RECURSION APPROACH
#
# def recur(number,instruction):
#     if instruction=="":
#         return [recur(number,i)for i in data]
#     value = calculate(number,instruction)
#     if value in numbers:
#         return
#     numbers.add(value)
#     return [recur(value,i)for i in data]
# 
# recur("0","")