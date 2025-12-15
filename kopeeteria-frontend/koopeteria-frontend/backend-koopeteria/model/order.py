from dataclasses import dataclass
from typing import Optional

@dataclass
class Order:
    id: Optional[int] = None
    order_name: Optional[str] = None
    price: Optional[float] = 0.0
    is_discounted: bool = False

    def to_dict_for_client(self):
        return {
            "id": self.id,
            "orderName": self.order_name,
            "price": self.price,
            "discounted": self.is_discounted  # <-- return boolean
        }
