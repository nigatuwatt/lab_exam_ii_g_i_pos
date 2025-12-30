def calculate_sub_total(price, quantity):
    return price * quantity

def calculate_grand_total(*sub_totals):
    return sum(sub_totals)

def calculate_tax(taxable_total, tax_rate):
    return taxable_total * tax_rate

def calculate_payable_total(grand_total, tax):
    return grand_total + tax