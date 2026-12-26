def add(input1:int, input2:int) -> int:
    if isinstance(input1, int) and isinstance(input2, int):
        result = input1 + input2
        print(f"The addition of {input1} + {input2} is {result}")
        return result
 
    raise TypeError("Both inputs must be integers")
 
 
result = add(10, 20)
print(result)