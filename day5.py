from aoc26.args import load_args
from dataclasses import dataclass

from enum import Enum
from itertools import product

@dataclass
class AppendNum:
    n: int

@dataclass
class MultiplyNum:
    n: int

@dataclass
class DivideNum:
    n: int

@dataclass
class ReplaceNum:
    a: int
    b: int

class OrderType(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCT = 5
    BKSP = 6

@dataclass
class Order:
    t: OrderType
    data: AppendNum | MultiplyNum | DivideNum | ReplaceNum | None


def append_num(n: int, append_n: int) -> int:
    return int(f"{n}{append_n}")

def pop_num(n: int) -> int:
    n_str = str(n)
    if len(n_str) == 1:
        return 0
    return int(n_str[:-1])

def mul_num(n: int, i: int) -> int:
    return n * i

def div_num(n: int, i: int) -> int:
    return n // i

def map_num(n: int, f: int, t: int) -> int:
    m = [x if int(x) != f else str(t) for x in str(n)]
    return int("".join(m))

def to_oct(n: int) -> int:
    return int(oct(n)[2:])

def map_order(ord_str: str) -> Order:
    if not (ord_str.startswith("[") and ord_str.endswith("]")): 
        raise ValueError(f"Invalid order: {ord_str}")

    ord_str = ord_str.strip("[]")
    if len(ord_str) == 1 and ord_str.isdigit():
        return Order(OrderType.APPEND, AppendNum(int(ord_str)))
    elif len(ord_str) == 2 and ord_str[0] == "*" and ord_str[1].isdigit():
        return Order(OrderType.MULTIPLY, MultiplyNum(int(ord_str[1])))
    elif len(ord_str) == 2 and ord_str[0] == "/" and ord_str[1].isdigit():
        return Order(OrderType.DIVIDE, DivideNum(int(ord_str[1])))
    elif len(ord_str) == 4 and ord_str[1:3] == "->" and ord_str[0].isdigit() and ord_str[3].isdigit():
        return Order(OrderType.REPLACE, ReplaceNum(int(ord_str[0]), int(ord_str[3])))
    elif ord_str == "oct":
        return Order(OrderType.OCT, None)
    elif ord_str == "bksp":
        return Order(OrderType.BKSP, None)
    else: 
        raise ValueError(f"Invalid order: {ord_str}")

def execute_order(prev: int, ord: Order) -> int:
    match ord:
        case Order(OrderType.APPEND, data):
            return append_num(prev, data.n)
        case Order(OrderType.MULTIPLY, data):
            return mul_num(prev, data.n)
        case Order(OrderType.DIVIDE, data):
            return div_num(prev, data.n)
        case Order(OrderType.REPLACE, data):
            return map_num(prev, data.a, data.b)
        case Order(OrderType.OCT, _):
            return to_oct(prev)
        case Order(OrderType.BKSP, _):
            return pop_num(prev)
        case _:
            return prev

def execute_orders(ord_list: list[Order]) -> int:
    n = 0
    for o in ord_list:
        n = execute_order(n,o)
    return n


def main():
    args = load_args("Day5")
    orders = []
    results = []
    with open(args["input"],"r") as file:
        for o in file.readline().strip().split(" "):
            orders.append(map_order(o))
    for comb in product(orders, repeat=3):
        results.append(execute_orders(comb))
    results = set(results)
    total = 0
    for n in results:
        total += n
    print(f"Resultado final: {total}")
    

    # print(f"ORDERS: {ord} -> {n}")

if __name__ == "__main__":
    main()
