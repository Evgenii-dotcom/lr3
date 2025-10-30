from functools import reduce
nums = [5, 5, 5, 5, 5]

product = reduce(lambda x,y:x+y, nums)

print(product)