from labtogit4.Independentclass import DiscountCalculator


class OrderService:
    def __init__(self, calculator: DiscountCalculator | None = None):
        # Впровадження залежності через конструктор
        self.calculator = calculator if calculator is not None else DiscountCalculator()

    def checkout(self, items_total: float | int, discount_percent: float | int) -> dict:
        final_price = self.calculator.apply_discount(items_total, discount_percent)
        return {"status": "created", "final_price": final_price}