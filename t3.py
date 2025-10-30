import random

def random_number_generator(start, end, count):
	for _ in range(count):
		yield random.uniform(start, end)


print("5 случайных чисел от 1 до 100:")
for i, num in enumerate(random_number_generator(1, 100, 5), 1):
	print(f"  Число {i}: {num:.2f}")