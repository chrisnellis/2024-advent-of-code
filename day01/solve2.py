list1 = []
list2 = []

with open('input.txt') as f:
    input_file = f.read()
    for line in input_file.splitlines():
        separated_line = line.split('   ')
        list1.append(int(separated_line[0]))
        list2.append(int(separated_line[1]))

similarity_score = 0

for idx, item in enumerate(list1):
    count_in_list2 = list2.count(item)
    similarity_score += (count_in_list2 * item)

print(similarity_score)