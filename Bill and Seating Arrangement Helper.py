def total_bill(bill_amount, tip_perc):
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"Please pay ${total}")
    return total
total_bill(150, 20)
def seating_arrangements(guests):
    """This recursive function will find the seating arrangements for the guests."""
    if guests == 0 or guests == 1:
        return 1
    else:
        return guests * seating_arrangements(guests - 1)
print(seating_arrangements.__doc__)
print("The seating arrangements for 1 guest:", seating_arrangements(1))
print("The seating arrangements for 2 guest", seating_arrangements(2))
print("The seating arrangements for 3 guest:", seating_arrangements(3))
print("The seating arrangements for 5 guest:", seating_arrangements(5))