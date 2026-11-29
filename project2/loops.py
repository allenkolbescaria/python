def power(base, exponent):
    result = 1

    if exponent < 0:
        base=1 / base
        exponent=-exponent

    for _ in range(exponent):
        result *= base

    return result
base_num = float(input("Enter the base number: "))
exp_num = int(input("Enter the exponent (integer): "))
answer = power(base_num, exp_num)
print(f"{base_num} raised to the power of {exp_num} is {answer}")