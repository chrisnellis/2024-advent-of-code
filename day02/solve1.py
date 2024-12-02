passable_routes = 0

with open('input.txt') as f:
    input_file = f.read()
    for line in input_file.splitlines():
        separated_line = line.split(' ')
        last_distance = None
        is_safe = True
        is_increasing = False
        is_decreasing = False
        for point in separated_line:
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
                        is_safe = False
                        break
                    elif is_decreasing and not (last_distance > int(point)):
                        is_safe = False
                        break
                if abs(last_distance - int(point)) > 3 or abs(last_distance - int(point)) == 0:
                    is_safe = False
                    break
                last_distance = int(point)
        if is_safe:
            passable_routes += 1

print(passable_routes)
