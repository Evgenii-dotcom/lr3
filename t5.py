import random

def infinite_random_data_generator() :
    data_types = ['int', 'float', 'string', 'bool']
    
    while True:
        data_type = random.choice(data_types)
        
        if data_type == 'int':
            yield random.randint(-1000, 1000)
        elif data_type == 'float':
            yield random.uniform(-1000.0, 1000.0)
        elif data_type == 'string':
            length = random.randint(1, 20)
            chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
            yield ''.join(random.choice(chars) for _ in range(length))
        elif data_type == 'bool':
            yield random.choice([True, False])
    
generator = infinite_random_data_generator()
print("Первые 10 элементов бесконечного генератора:")
for i, data in enumerate(generator, 1):
    print(f"  Элемент {i}: {data} ({type(data).__name__})")
    if i >= 10:
        break