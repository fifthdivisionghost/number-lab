from numbers_lab import (count_one_bits, digit_sum, gcd, is_armstrong,
                         is_palindrome, is_power_of_two, is_prime, lcm,
                         reverse_number)


def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("That is not a whole number.")


def report(n):
    print(f"Digit sum     : {digit_sum(n)}")
    print(f"Reversed      : {reverse_number(n)}")
    print(f"Palindrome    : {is_palindrome(n)}")
    print(f"Armstrong     : {is_armstrong(n)}")
    print(f"Prime         : {is_prime(n)}")
    print(f"Power of two  : {is_power_of_two(n)}")
    print(f"Binary / hex  : {bin(n)} / {hex(n)}")
    print(f"1 bits        : {count_one_bits(n)}")


def main():
    while True:
        choice = input("\n1) Inspect a number  2) GCD and LCM  q) Quit: ").strip()
        if choice == "1":
            report(read_int("Number: "))
        elif choice == "2":
            a, b = read_int("First: "), read_int("Second: ")
            print(f"GCD = {gcd(a, b)}, LCM = {lcm(a, b)}")
        elif choice == "q":
            break
        else:
            print("Pick 1, 2 or q.")


if __name__ == "__main__":
    main()
