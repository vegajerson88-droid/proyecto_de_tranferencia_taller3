def calculate_discount(quantity: int, customer: str) -> float:
    """
    Calcula el descuento aplicable a una venta.
    - 10% si quantity >= 10
    - +5% adicional si customer == "vip"
    """
    discount = 0.0
    if quantity >= 10:
        discount += 0.10
    if customer == "vip":
        discount += 0.05
    return discount


def calculate_sale_total(sale: dict) -> float:
    """
    Calcula el total de una venta individual.
    Raises:
        ValueError: si el status no es "ok".
    """
    if sale.get("status") != "ok":
        raise ValueError(f"Venta inválida (status='{sale.get('status')}'): {sale}")

    price    = sale["price"]
    quantity = sale["qty"]
    customer = sale["customer"]

    discount = calculate_discount(quantity, customer)
    subtotal = price * quantity
    total    = subtotal * (1 - discount)
    return total


def calculate_total(sales: list) -> tuple:
    """
    Suma todas las ventas válidas. Retorna (total, lista_de_invalidas).
    No imprime nada — el I/O queda fuera.
    """
    total         = 0.0
    invalid_sales = []

    for sale in sales:
        try:
            total += calculate_sale_total(sale)
        except ValueError:
            invalid_sales.append(sale)

    return total, invalid_sales


def report_invalid_sales(invalid_sales: list) -> None:
    """Imprime las ventas inválidas. Separado del cálculo."""
    for sale in invalid_sales:
        print(f"Venta inválida ignorada: {sale}")


# --- Programa principal ---
ventas = [
    {"status": "ok",  "price": 100, "qty": 2,  "customer": "normal"},
    {"status": "ok",  "price": 50,  "qty": 10, "customer": "normal"},
    {"status": "ok",  "price": 200, "qty": 10, "customer": "vip"},
    {"status": "bad", "price": 80,  "qty": 3,  "customer": "normal"},
]

total, invalidas = calculate_total(ventas)
report_invalid_sales(invalidas)
print(f"TOTAL: {total}")