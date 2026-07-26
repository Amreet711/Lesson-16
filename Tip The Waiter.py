def total_tip(bill, tip_val):
    tip=bill+(tip_val*bill*0.01)
    rounded_tip=round(tip)
    print(f"Your amount is {rounded_tip}")
total_tip(125,20)
total_tip(230,15)