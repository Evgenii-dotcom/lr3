from functools import reduce
import time

def log_function_call(func):
    def wrapper(*args, **kwargs):
        print(f"Вызов функции: {func.__name__}")
        print(f"Аргументы: args={args}, kwargs={kwargs}")
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функция {func.__name__} завершила работу за {end_time - start_time:.6f} секунд")
        print(f"Результат: {result}")
        return result
    return wrapper

@log_function_call
def sum_with_reduce(numbers):
    return reduce(lambda x, y: x + y, numbers)

sum_with_reduce([5,5,5,5,5])