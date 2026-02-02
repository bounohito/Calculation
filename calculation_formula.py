Error_Message = "A ghost appeared"

def error_occurred():
    print(Numbers)
    print(Signs)
    print(Open_Paren)
    print(Close_Paren)
    global error
    global Error_Message

    error = True
    print(Error_Message)


def act_cal():

    # Find parentheses and calculate.
    i = 0

    while i < len(Numbers):
        if i in Open_Paren:
            paren_start = i

        if i in Close_Paren:

            # When it finds a closing parenthesis, calculate inside it.
            paren_end = i
            message = cal_in_paren(paren_start, paren_end)
            if message == 'except':
                error_occurred()
                return

            # Remove calculated parentheses and close them up.
            Open_Paren.remove(paren_start)
            Close_Paren.remove(paren_end)

            for idx, num in enumerate(Open_Paren):
                if num > paren_start:
                    Open_Paren[idx] -= paren_end - paren_start

            for idx, num in enumerate(Close_Paren):
                if num > paren_start:
                    Close_Paren[idx] -= paren_end - paren_start

            i = -1

        i += 1

    # Finally calculate the whole
    message = cal_in_paren(0, len(Numbers) - 1)
    if message == 'except':
        error_occurred()
        return


def cal_in_paren(start, end):

    # Find multiplication and division, and calculate.
    i = start

    while i < end:
        if Signs[i] == "*":
            Numbers.insert(i + 2, Numbers[i] * Numbers[i+1])

            erase_num_and_sign(i)

            i -= 1
            end -= 1

        elif Signs[i] == "/":

            # Stop if dividing by 0.
            if Numbers[i+1] == 0:
                return 'except'

            Numbers.insert(i + 2, Numbers[i] / Numbers[i+1])

            erase_num_and_sign(i)

            i -= 1
            end -= 1

        i += 1


    # Find addition and subtraction, and calculate.
    i = start

    while i < end:
        if Signs[i] == "+":
            Numbers.insert(i + 2, Numbers[i] + Numbers[i+1])

            erase_num_and_sign(i)

            i -= 1
            end -= 1

        elif Signs[i] == "-":
            Numbers.insert(i + 2, Numbers[i] - Numbers[i+1])

            erase_num_and_sign(i)

            i -= 1
            end -= 1

        i += 1


def erase_num_and_sign(i):
    Numbers.pop(i)
    Numbers.pop(i)
    Signs.pop(i)


def push_number(token):
    global neg
    global neg_change

    try:
        if neg_change:
            Numbers.append(-float(token))
            neg_change = False

        else:
            Numbers.append(float(token))

        neg = False

    except ValueError:
        error_occurred()


while True:
    formura = input("Please enter the calculation formula: ")
    error =(formura.strip() == "")


    if not error:

        # Organize entered expressions for calculation.
        Numbers = []
        Signs = []
        Open_Paren = []
        Close_Paren = []
        paren_nest = 0
        number = ""
        neg = False
        neg_change = False

        for num in formura:
            if num in " =":
                continue

            elif (num.isdigit()) or (num == "."):
                if number == "":
                    if len(Numbers) > len(Signs):
                        Signs.append("*")

                number += num


            else:
                if num == "+":
                    if not len(Signs) in Close_Paren:
                        if number == "":
                            push_number(0)

                        else:
                            push_number(number)

                        number = ""

                elif num == "-":
                    if not len(Signs) in Close_Paren:
                        if number == "":

                            # Just change to negative.
                            neg = True
                            neg_change = not neg_change

                        else:
                            push_number(number)

                        number = ""


                elif num == "*":
                    if not len(Signs) in Close_Paren:
                        if number == "":
                            push_number(1)

                        else:
                            push_number(number)

                        number = ""

                elif num == "/":
                    if not len(Signs) in Close_Paren:
                        if number == "":
                            push_number(1)

                        else:
                            push_number(number)

                        number = ""


                elif num in "({[":
                    if neg:
                        if number == "":
                            push_number(1)

                            if Signs != [] and not len(Signs) in Open_Paren:

                                # Fucking Nest
                                if Signs[-1] == "/":
                                    Signs.append("/")

                        else:
                            push_number(number)

                    elif number != "":
                        push_number(number)
                        number = ""

                    if len(Numbers) > len(Signs):
                        Signs.append("*")

                    Open_Paren.append(len(Numbers))

                    paren_nest += 1

                elif num in ")}]":
                    paren_nest -= 1

                    if paren_nest < 0:
                        error_occurred()
                        break

                    if number == "":
                        if len(Numbers) == len(Signs):
                            if Signs == []:
                                push_number(0)

                            else:
                                if Signs[-1] in "+-":
                                    push_number(0)

                                else:
                                    push_number(1)

                    else:
                        push_number(number)
                        number = ""

                    Close_Paren.append(len(Signs))


                else:
                    error_occurred()
                    break


                if not (num in "()" or neg):
                    Signs.append(num)


    if not error:
        if paren_nest != 0:
            error_occurred()
            continue

        if Signs != []:

            if not len(Signs) in Close_Paren:
                if number == "":
                    if Signs[-1] in "+-":
                        push_number(0)

                    else:
                        push_number(1)

                else:
                    push_number(number)

            # actually calculate.
            print(Numbers)
            print(Signs)
            print(Open_Paren)
            print(Close_Paren)

            act_cal()

            if not error:
                print("Answer is...")
                print(round(Numbers[0], 8))