"""A simple program to calculate the total price."""

"""A simple program to calculate the total price."""


def calculate_total(price, quantity):
    """Calculate the total cost."""
    return price * quantity


def main():
    """Run the main program."""
    price = 100
    quantity = 5

    result = calculate_total(price, quantity)

    print("Total:", result)


if __name__ == "__main__":
    main()