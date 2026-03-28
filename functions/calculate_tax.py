def calculate_total(price,discount,tax_rate):

    tax = price*tax_rate
    final_price = price+tax-discount

    print(f"Total: ${final_price}");

calculate_total(price=100, discount=10, tax_rate=0.05);

   