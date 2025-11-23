import sys

def is_luhn_valid(card_number):
    """
    Checks if a credit card number is valid using the Luhn algorithm.
    """
    try:
        digits = [int(d) for d in str(card_number)]
    except ValueError:
        return False

    if len(digits) < 13 or len(digits) > 19:
        return False

    # 1. Double every second digit from the right
    for i in range(len(digits) - 2, -1, -2):
        doubled = digits[i] * 2
        # 2. If doubling results in a two-digit number, add the digits
        if doubled > 9:
            doubled -= 9
        digits[i] = doubled

    # 3. Sum all digits
    total = sum(digits)

    # 4. If the sum is divisible by 10, the card is valid
    return total % 10 == 0

def main():
    """
    Reads credit card details from stdin, validates them, and prints the live cards.
    """
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        parts = line.split('|')
        if len(parts) >= 1:
            card_number = parts[0]
            if is_luhn_valid(card_number):
                print(line)

if __name__ == "__main__":
    main()
