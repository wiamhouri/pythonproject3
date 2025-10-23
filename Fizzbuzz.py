def Fizzbuzz(value: int) -> str:
    if value % 3 == 0 and value % 5 == 0:
        return 'fizzbuzz'
    if value % 3 == 0:
        return 'fizz'
    if value % 5 == 0:
        return 'buzz'
    return str(value)