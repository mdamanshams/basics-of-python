# def is_prime(n):
#     if n < 2:
#         return "not prime"

#     i = 2
#     while i * i <= n:
#         if n % i == 0:
#             return "not prime"
#         i = i + 1

#     return "prime"


# print(is_prime(97))   # prime
# print(is_prime(96))   # not prime


def is_prime(n):
    if n < 2:
        return "not prime"

    i = 2
    while i * i <= n:
        if n % i == 0:
            return "not prime"
        i = i + 1

    return "prime"


n = int(input("Enter a number: "))
print(n, "is", is_prime(n))