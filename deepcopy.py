import copy as c

numbers=[1,2,[3,4],5,6,7,8,9]
print(numbers)
print(numbers[2][1])

numbersscopy=numbers.copy()

numberscopy=c.deepcopy(numbers)
numberscopy[2][1]=45
print(numberscopy)
print(numbersscopy)
