class FibonacciIterator:
    def __init__(self, max_count = 10):
        self.max_count = max_count
        self.count = 0
        self.a, self.b = 0, 1
    
    def __iter__(self) -> 'FibonacciIterator':
        return self
    
    def __next__(self) -> int:
        if self.count >= self.max_count:
            raise StopIteration
        
        if self.count == 0:
            result = self.a
        elif self.count == 1:
            result = self.b
        else:
            self.a, self.b = self.b, self.a + self.b
            result = self.b
        
        self.count += 1
        return result


print("Первые 15 чисел Фибоначчи:")
fib_iter = FibonacciIterator(15)
for i, num in enumerate(fib_iter, 1):
    print(f"  F({i}): {num}")
