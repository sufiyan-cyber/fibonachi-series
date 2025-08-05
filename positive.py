def positivity(numbers):
    list2 = []
    for i in numbers:
        if i > 0:
            list2.append(i)
    return list2


print("Enter the number of elements:")
n = int(input("Enter the total number now: "))

input_list = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    input_list.append(element)


positive_numbers = positivity(input_list)
print("Positive numbers are:", positive_numbers)
