def main():

    print("Input a math formula")
    input_from_user = input()
    
    print(f"\033[F\033[K{input_from_user} = {perform_calculation(input_from_user)}")
    return 0

def perform_operation(operator, numbers):

    if operator == "+":
        return add(numbers[0], numbers[1])
    elif operator == "-":
        return subtract(numbers[0], numbers[1])
    elif operator == "*" or operator == "x" or operator == "X":
        return multiply(numbers[0], numbers[1])
    elif operator == "/":
        return divide(numbers[0], numbers[1])
    else:
        raise ValueError(f"Unsupported operator: {operator}")
def perform_calculation(user_input):
    # Lets assume we have Number + Operator + Number + Operator.... + Number. 
    
    Operators = ""
    Current_numbers = []

    # Input could be 1 + 3 + 4 + 5.... 
    Current_sum = 0 

    if len(user_input) <= 2 or not user_input[-1].isdigit():
        raise ValueError("Input is wrong, either to small function or last character is not a number.")
    
    for inputs in user_input: 
        if inputs.isdigit():

            if (len(Current_numbers) == 0 and Operators != ""): # The first number could be negative! adjust. 
                Current_numbers.append(perform_operation(Operators, [0, int(inputs)]))
            else: 
                Current_numbers.append(int(inputs))
            
        else:
            Operators = (inputs) 
            

        if len(Current_numbers) == 2: #The sequence will be 1+2 so expected numbers should be 2. 
            Current_sum = perform_operation(Operators, Current_numbers)
            Current_numbers = [Current_sum] # Reset the numbers to the current sum for the next
    return Current_sum
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b    

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    main()