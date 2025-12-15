from abc import ABC, abstractmethod
from typing import List, Optional
from model.order import Order
from model.order_total import OrderTotal

class OrderService(ABC):

    @abstractmethod
    def get_all_orders(self) -> List[Order]:
        pass

    @abstractmethod
    def get_order_by_id(self, id: int) -> Optional[Order]:
        pass

    @abstractmethod
    def add_order(self, order: Order) -> Order:
        pass

    @abstractmethod
    def update_order(self, id: int, order: Order) -> Optional[Order]:
        pass

    @abstractmethod
    def total_order(self) -> OrderTotal:
        pass

    @abstractmethod
    def deleted_order(self, id: int) -> bool:
        pass
