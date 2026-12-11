"""정리할 여지를 남긴 배송비 계산 코드다. 계산 규칙은 올바르다."""
import math

def calculate_shipping(order_total,remote_area=False):
    shipping_fee=0 if order_total>=50000 else 3000
    if remote_area:
        shipping_fee+=3000
    return shipping_fee
