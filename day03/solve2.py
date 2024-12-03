import re

final_result = 0

with open('input.txt') as f:
    input_file = f.read()
    multiplication_enabled = True
    for line in input_file.splitlines():
        mul_operator = ""
        do_dont_operator = ""
        inside_mul_operator = False

        for character in line:
            # parse do don't operations
            if character == "d":
                do_dont_operator += character
                mul_operator = ""
            elif do_dont_operator == "d" and character == "o":
                do_dont_operator += character
            elif do_dont_operator == "do" and (character == "(" or character == "n"):
                do_dont_operator += character
            elif do_dont_operator == "do(" and character == ")":
                multiplication_enabled = True
                do_dont_operator = ""
            elif do_dont_operator == "don" and character == "'":
                do_dont_operator += character
            elif do_dont_operator == "don'" and character == "t":
                do_dont_operator += character
            elif do_dont_operator == "don't" and character == "(":
                do_dont_operator += character
            elif do_dont_operator == "don't(" and character == ")":
                multiplication_enabled = False
                do_dont_operator = ""

            # parse mul operations
            elif character == "m":
                mul_operator = "m"
            elif mul_operator == "m":
                if character == "u":
                    mul_operator += character
                else:
                    mul_operator = ""
            elif mul_operator == "mu":
                if character == "l":
                    mul_operator += character
                else:
                    mul_operator = ""
            elif mul_operator == "mul":
                if character == "(":
                    mul_operator += character
                else:
                    mul_operator = ""
            elif mul_operator == "mul(":
                if character.isnumeric():
                    inside_mul_operator = True
                    mul_operator += character
                else:
                    mul_operator = ""
            elif inside_mul_operator:
                mul_operator += character
                if re.search('mul\([0-9]{1,3},[0-9]{1,3}\)', mul_operator) is not None:
                    first_number = int(mul_operator.split('mul(')[1].split(',')[0])
                    second_number = int(mul_operator.split('mul(')[1].split(',')[1].split(')')[0])
                    if multiplication_enabled:
                        final_result += (first_number * second_number)
                    mul_operator = ""


print(final_result)
