class DiscountCalculator:
    def apply_discount(self, price: float | int, discount_percent: float | int) -> float | int:
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        if not 0 <= discount_percent <= 100:
            raise ValueError("Знижка має бути в межах від 0 до 100%")
        return round(price * (1 - discount_percent / 100), 2)