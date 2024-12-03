import re

final_result = 0

with open('input.txt') as f:
    input_file = f.read()
    for line in input_file.splitlines():
        current_string = ""
        # This is wrong and should be outside of this loop
        inside_mul_operator = False

        for character in line:
            if character == "m":
                current_string = "m"
            elif current_string == "m":
                if character == "u":
                    current_string += character
                else:
                    current_string = ""
            elif current_string == "mu":
                if character == "l":
                    current_string += character
                else:
                    current_string = ""
            elif current_string == "mul":
                if character == "(":
                    current_string += character
                else:
                    current_string = ""
            elif current_string == "mul(":
                if character.isnumeric():
                    inside_mul_operator = True
                    current_string += character
                else:
                    current_string = ""
            elif inside_mul_operator:
                current_string += character
                if re.search('mul\([0-9]{1,3},[0-9]{1,3}\)', current_string) is not None:
                    first_number = int(current_string.split('mul(')[1].split(',')[0])
                    second_number = int(current_string.split('mul(')[1].split(',')[1].split(')')[0])
                    final_result += (first_number * second_number)
                    current_string = ""


print(final_result)
