

status = input("Start calculator? ( y/n ) ")
status = status.lower()
while status == 'y':
    try:
        num1 = int(input("Enter a number one: "))
        num2 = int(input("Enter a number two: "))
    except:
        print("invalid number")
        break

    operator = input("Enter a operator ( +, -, x, /):  ")


    match operator:
        case "+":
            result = num1 + num2
        case "-":
            result = num1 - num2
        case "x":
            result = num1 * num2
        case "/":
            try:
                result = num1 / num2
            except ZeroDivisionError as e:
                print("Error, ", e)
                break
        case _:
            print("Invalid operator")
            break

    print(f"{num1} {operator} {num2} = {result}")
    status = input("Continue? ( y/n ) ")
    status = status.lower()

 # Menssagem de quando o programa ira encerrar
print("Closing...")




