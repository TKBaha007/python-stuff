# Pizza order receipt program
# Input: customer name and number of pizzas
# Processing: validates pizza count, calculates subtotal and tax
# Output: formatted order receipt

PIZZA_PRICE = 11.99
TAX_RATE = 0.0675


def get_pizza_count():
    """
    Purpose: Ask until the customer enters a pizza count from 1 to 10.
    Parameters: None
    Returns: The valid pizza count as an integer
    """
    while True:
        count = int(input("How many pizzas? (1-10): "))

        if 1 <= count <= 10:
            return count

        print("Please enter 1 to 10.")


def calculate_subtotal(pizzas):
    """
    Purpose: Calculate the cost of the pizzas before tax.
    Parameters: pizzas - the number of pizzas
    Returns: The subtotal
    """
    return pizzas * PIZZA_PRICE


def calculate_tax(subtotal):
    """
    Purpose: Calculate the sales tax for a subtotal.
    Parameters: subtotal - the cost before tax
    Returns: The sales tax
    """
    return subtotal * TAX_RATE


def print_receipt(name, pizzas, subtotal, tax):
    """
    Purpose: Print the formatted order receipt.
    Parameters: name - customer name, pizzas - pizza count,
                subtotal - cost before tax, tax - sales tax
    Returns: None
    """
    print()
    print(f"--- Order for {name} ---")
    print(f"Pizzas:    {pizzas}")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Tax:       ${tax:.2f}")
    print(f"Total:     ${subtotal + tax:.2f}")


def main():
    """
    Purpose: Coordinate input, calculations, and receipt output.
    Parameters: None
    Returns: None
    """
    name = input("Name for the order: ")
    pizzas = get_pizza_count()
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)
    print_receipt(name, pizzas, subtotal, tax)


if __name__ == "__main__":
    main()
