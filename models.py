"""models.py"""
#Содержит минимум 3 data-класса (шаг 8).
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Customer:
    """Шаг 8: data-класс 1."""
    id: int
    name: str
    balance: float = 0.0
    tags: List[str] = field(default_factory=list)

@dataclass
class Product:
    """Шаг 8: data-класс 2."""
    sku: str
    name: str
    price: float  #В единицах валюты.
    weight: float = 0.0

@dataclass
class Order:
    """Шаг 8: data-класс 3."""
    id: int
    customer_id: int
    items: List[Product] = field(default_factory=list)
    total: float = 0.0
    metadata: Dict = field(default_factory=dict)
