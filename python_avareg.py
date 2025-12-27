numbers = []

# 10 numbers user থেকে নাও
for i in range(10):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

average = sum(numbers) / len(numbers)
print("Average is:", average)
