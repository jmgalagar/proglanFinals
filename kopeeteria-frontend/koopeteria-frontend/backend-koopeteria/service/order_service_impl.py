from service.order_service import OrderService
from model.order import Order
from model.order_total import OrderTotal

class OrderServiceImpl(OrderService):

    _db = {}
    _next_id = 1
    DISCOUNT_RATE = 0.95

    def get_all_orders(self):
        return list(self._db.values())

    def get_order_by_id(self, id):
        return self._db.get(id)

    def add_order(self, order: Order):
        order.id = self._next_id
        self._next_id += 1
        self._db[order.id] = order
        return order

    def update_order(self, id, order: Order):
        existing = self._db.get(id)
        if not existing:
            return None

        if order.order_name is not None:
            existing.order_name = order.order_name
        if order.price is not None:
            existing.price = order.price
        if order.is_discounted is not None:
            existing.is_discounted = order.is_discounted

        return existing

    def total_order(self):
        regular = sum(float(o.price) for o in self._db.values() if o.price is not None)
        discounted = sum(
            float(o.price) * self.DISCOUNT_RATE if o.is_discounted else float(o.price)
            for o in self._db.values() if o.price is not None
        )
        return OrderTotal(regular, discounted)

    def deleted_order(self, id):
        return self._db.pop(id, None) is not None
