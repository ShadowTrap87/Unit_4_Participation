import random

#random list
random_list = [random.randint(1, 10) for _ in range (100) ]

#Sum of list
sum = sum(random_list)
print (f"Sum: {sum}")

#Average of sum
avg = sum / len(random_list)
print (f"Average: {avg}")