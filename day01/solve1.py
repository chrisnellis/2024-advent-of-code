list1 = []
list2 = []

with open('input.txt') as f:
    input_file = f.read()
    for line in input_file.splitlines():
        separated_line = line.split('   ')
        list1.append(int(separated_line[0]))
        list2.append(int(separated_line[1]))

list1.sort()
list2.sort()

total_distance = 0

for idx, item in enumerate(list1):
    abs_diff = abs(item - list2[idx])
    total_distance += abs_diff

print(total_distance)