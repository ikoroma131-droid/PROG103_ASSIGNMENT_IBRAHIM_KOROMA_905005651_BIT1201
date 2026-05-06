
#   SMALL BUSINESS SALES CALCULATOR
#   Developer: [Ibrahim Koroma]
#   Date:   2026


#          CONSTANTS
VAT_RATE = 0.15          # 15% Value Added Tax
BULK_MIN_QTY = 10        # Minimum quantity for bulk discount
BULK_DISCOUNT = 0.12     # 12% bulk discount
LOYALTY_DISCOUNT = 0.05  # 5% loyalty discount for 3+ items purchased


#         FUNCTIONS

def show_menu():
    print("\n" + "*" * 50)
    print("*     SMALL BUSINESS SALES CALCULATOR        *")
    print("*" * 50)
    print("*  1. Record a new sale                       *")
    print("*  2. Display all sales & business report     *")
    print("*  3. Find a product sale record              *")
    print("*  4. Quit program                            *")
    print("*" * 50)


def enter_sale():
    print("\n--- New Sale Entry ---")

    product = input("  Enter product name     : ").strip()
    seller  = input("  Enter seller name      : ").strip()

    while True:
        try:
            qty = int(input("  Enter quantity sold    : "))
            if qty > 0:
                break
            print("  [!] Quantity must be greater than zero.")
        except ValueError:
            print("  [!] Please type a whole number.")

    while True:
        try:
            price = float(input("  Enter unit price (Le)  : "))
            if price > 0:
                break
            print("  [!] Price must be greater than zero.")
        except ValueError:
            print("  [!] Please type a valid number.")

    loyalty = input("  Is this a loyalty customer? (yes/no): ").strip().lower()
    is_loyal = loyalty == "yes"

    return {
        "product": product,
        "seller": seller,
        "qty": qty,
        "price": price,
        "loyal": is_loyal
    }


def compute_sale(qty, price, is_loyal):
    subtotal = qty * price

    # Decide discount type using if / elif / else
    if qty >= BULK_MIN_QTY and is_loyal:
        discount_rate = BULK_DISCOUNT + LOYALTY_DISCOUNT
        discount_label = "Bulk + Loyalty (17%)"
    elif qty >= BULK_MIN_QTY:
        discount_rate = BULK_DISCOUNT
        discount_label = "Bulk Discount (12%)"
    elif is_loyal:
        discount_rate = LOYALTY_DISCOUNT
        discount_label = "Loyalty Discount (5%)"
    else:
        discount_rate = 0.0
        discount_label = "No Discount"

    discount_amt  = subtotal * discount_rate
    after_discount = subtotal - discount_amt
    vat_amt        = after_discount * VAT_RATE
    total          = after_discount + vat_amt

    return subtotal, discount_amt, discount_label, vat_amt, total


def print_receipt(record):
    subtotal, discount, label, vat, total = compute_sale(
        record["qty"], record["price"], record["loyal"]
    )

    print("\n ")
    print("SALES RECEIPT")
    print("  ")
    print(f"  Product      : {record['product']}")
    print(f"  Seller       : {record['seller']}")
    print(f"  Quantity     : {record['qty']}")
    print(f"  Unit Price   : Le {record['price']:>10,.2f}")
    print(f"  Subtotal     : Le {subtotal:>10,.2f}")
    print(f"  Discount     : Le {discount:>10,.2f}  [{label}]")
    print(f"  VAT (15%)    : Le {vat:>10,.2f}")
    print(f" ")
    print(f"  TOTAL DUE    : Le {total:>10,.2f}")
    print(f"  ")
    if record["loyal"]:
        print("  ** Loyalty Customer — Thank you! **")


def find_product(records):
    if not records:
        print("\n  [!] No records available yet.")
        return

    keyword = input("\n  Enter product name to search: ").strip().lower()
    matches = []

    for r in records:
        if keyword in r["product"].lower():
            matches.append(r)

    if matches:
        print(f"\n  Found {len(matches)} matching record(s):\n")
        for r in matches:
            print_receipt(r)
    else:
        print("  [!] No product found matching that name.")


def business_report(records):
    if not records:
        print("\n  [!] No sales recorded yet.")
        return

    print("\n ")
    print("FULL BUSINESS REPORT")
    print("  ")

    grand_revenue  = 0.0
    grand_discount = 0.0
    grand_vat      = 0.0
    total_units    = 0
    best_product   = None
    best_total     = -1

    for i, r in enumerate(records, start=1):
        subtotal, discount, label, vat, total = compute_sale(
            r["qty"], r["price"], r["loyal"]
        )
        print(f"\n  Sale #{i}  |  {r['product']}  |  Seller: {r['seller']}")
        print(f"  Qty: {r['qty']}  |  Total: Le {total:,.2f}  |  {label}")

        grand_revenue  += total
        grand_discount += discount
        grand_vat      += vat
        total_units    += r["qty"]

        if total > best_total:
            best_total   = total
            best_product = r["product"]

    print("\n  ")
    print("SUMMARY")
    print(" ")
    print(f"  Total Sales Made   : {len(records)}")
    print(f"  Total Units Sold   : {total_units}")
    print(f"  Total Discounts    : Le {grand_discount:,.2f}")
    print(f"  Total VAT Collected: Le {grand_vat:,.2f}")
    print(f"  GROSS REVENUE      : Le {grand_revenue:,.2f}")
    print(f"  Best Selling Item  : {best_product}  (Le {best_total:,.2f})")

    # Performance rating using if / elif / else
    if grand_revenue >= 50000:
        rating = "OUTSTANDING"
    elif grand_revenue >= 20000:
        rating = "GOOD"
    elif grand_revenue >= 5000:
        rating = "AVERAGE"
    else:
        rating = "BELOW TARGET"

    print(f"  Business Rating    : {rating}")
    print("")


#        MAIN

def main():
    sales   = []
    running = True

    print("\n  *** Welcome to the Small Business Sales Calculator ***")
    print(f"  VAT: {int(VAT_RATE*100)}%  |  Bulk Discount: {int(BULK_DISCOUNT*100)}% (qty >= {BULK_MIN_QTY})  |  Loyalty: {int(LOYALTY_DISCOUNT*100)}%")

    while running:
        show_menu()
        choice = input("  Choose option (1-4): ").strip()

        if choice == "1":
            record = enter_sale()
            sales.append(record)
            print_receipt(record)
            print("\n  [✓] Sale recorded successfully!")

        elif choice == "2":
            business_report(sales)

        elif choice == "3":
            find_product(sales)

        elif choice == "4":
            print("\n  Thank you for using the Sales Calculator. Goodbye!\n")
            running = False

        else:
            print("  [!] Invalid option. Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()