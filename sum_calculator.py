"""
Program to calculate the sum of all numbers from 0 to n using a for loop
"""

def calculate_sum(n):
    """
    Calculate the sum of all numbers from 0 to n using a for loop

    Args:
        n: An integer representing the upper limit

    Returns:
        The sum of all numbers from 0 to n
    """
    sum_total = 0

    # Use for loop to add all numbers from 0 to n
    for i in range(n + 1):
        sum_total += i

    return sum_total


# Main program
if __name__ == "__main__":
    try:
        # Get input from user
        n = int(input("Enter an integer n: "))

        # Validate input
        if n < 0:
            print("Error: Please enter a non-negative integer")
        else:
            result = calculate_sum(n)
            print(f"The sum of all numbers from 0 to {n} is: {result}")

    except ValueError:
        print("Error: Please enter a valid integer")
