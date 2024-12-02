passable_routes = 0


def is_list_problematic(input_list: list):
    last_distance = None
    is_increasing = False
    is_decreasing = False
    for idx, point in enumerate(input_list):
        if last_distance is None:
            last_distance = int(point)
        else:
            if not is_increasing and not is_decreasing:
                if last_distance < int(point):
                    is_increasing = True
                else:
                    is_decreasing = True
            else:
                if is_increasing and not (last_distance < int(point)):
                    return True
                elif is_decreasing and not (last_distance > int(point)):
                    return True
            if abs(last_distance - int(point)) > 3 or abs(last_distance - int(point)) == 0:
                return True
            last_distance = int(point)
    return False


with open('input.txt') as f:
    input_file = f.read()
    for line in input_file.splitlines():
        separated_line = line.split(' ')
        copy_of_line = list(separated_line)
        output = is_list_problematic(separated_line)
        if output:
            for idx_to_remove in range(0, len(separated_line)):
                copy_of_line = list(separated_line)
                copy_of_line.pop(idx_to_remove)
                second_output = is_list_problematic(copy_of_line)
                if not second_output:
                    passable_routes += 1
                    break
        else:
            passable_routes += 1


print(passable_routes)
