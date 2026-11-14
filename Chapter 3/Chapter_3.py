# CIT-104: Prime Factorization
#
# Description:
# This program asks the user to enter a number
# between 2 and 100.
#
# It finds the prime factors of the number.
# If the number is prime, it prints PRIME.


def prime_factors(number):
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            factors.append(divisor)
            number = number // divisor
        else:
            divisor += 1

    if number > 1:
        factors.append(number)

    return factors


def main():
    while True:
        try:
            number = int(input("Input number (2-100): "))

            if 2 <= number <= 100:
                break

            print("Enter a number between 2 and 100.")

        except ValueError:
            print("Enter a valid whole number.")

    factors = prime_factors(number)

    if len(factors) == 1:
        print("PRIME")
    else:
        print(" ".join(str(factor) for factor in factors))


if __name__ == "__main__":
    main()