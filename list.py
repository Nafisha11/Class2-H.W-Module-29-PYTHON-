def main():
    try:
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        print("Original numbers:", numbers)

        squares = [n ** 2 for n in numbers]
        print("Squares:", squares)

        evens = [n for n in numbers if n % 2 == 0]
        print("Even numbers:", evens)

        odds = [n for n in numbers if n % 2 != 0]
        print("Odd numbers:", odds)

        greater_than_five = [n for n in numbers if n > 5]
        print("Numbers greater than 5:", greater_than_five)

        num_square_pairs = [(n, n ** 2) for n in numbers]
        print("Number-Square pairs:", num_square_pairs)

        fruits = ["apple", "banana", "cherry", "date"]
        upper_fruits = [fruit.upper() for fruit in fruits]
        print("Uppercase fruits:", upper_fruits)

        fruits_with_a = [fruit for fruit in fruits if 'a' in fruit]