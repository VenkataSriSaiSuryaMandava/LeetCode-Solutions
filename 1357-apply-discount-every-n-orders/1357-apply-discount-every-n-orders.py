class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count = 0
        self.n = n
        self.discount = discount
        self.productToPrice = {}

        for product, price in zip(products, prices):
            self.productToPrice[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        discount = self.discount if self.count % self.n == 0 else 0

        res = 0

        for prod, quantity in zip(product, amount):
            price = self.productToPrice[prod] * quantity
            res += price - (price * discount) / 100
        
        return res


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)