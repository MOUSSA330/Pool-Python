from functools import reduce, partial, lru_cache, singledispatch
import operator
from typing import Callable, Dict, Any


def spell_reducer(spells: list[int], operation: str) -> int:

    opera: Dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }
    res = reduce(opera[operation], spells)
    return res

# base_enchantment(power, element, target)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire = partial(base_enchantment, power=50, element="fire")
    ice = partial(base_enchantment, power=50, element="ice")
    lightning = partial(base_enchantment, power=50, element="lightning")

    return {
        "fire_enchant": fire,
        "ice_enchant": ice,
        "lightning_enchant": lightning
    }


@lru_cache(maxsize=3)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n-1) + memoized_fibonacci(n-2)


def spell_dispatcher() -> Callable:

    @singledispatch
    def spell(x: Any) -> str:
        return "Unknown spell"

    @spell.register
    def _(x: int) -> str:
        return f"Damage spell with power {x}"

    @spell.register
    def _(x: str) -> str:
        return f"Enchantment: {x}"

    @spell.register
    def _(x: list) -> str:
        return f"Multi-cast spell with {len(x)} spells"

    return spell


if __name__ == "__main__":
    try:
        print("Testing spell reducer...")
        print(f"Sum: {spell_reducer([10, 20, 30, 40], 'add')}")
        print(f"Product: {spell_reducer([10, 20, 30, 40], 'multiply')}")
        print(f"Max: {spell_reducer([10, 20, 30, 40], 'max')}")

        print("\nTesting memoized fibonacci...")
        print(f"Fib(10): {memoized_fibonacci(10)}")
        print(f"Fib(15): {memoized_fibonacci(15)}")
    except Exception as e:
        print(e)

# -------------------------------------------------
    # def enchant(power, element, target):
    #     return f"{element} enchant ({power}) on {target}"

    # dicte = partial_enchanter(enchant)
    # print(dicte["fire_enchant"](target="moussa"))
    # print(dicte["ice_enchant"](target="king"))
    # print(dicte["lightning_enchant"](target="ali"))
    # print(callable(dicte["ice_enchant"]))

    # fucnt = spell_dispatcher()
    # print(fucnt(3))
    # print(fucnt('asfds'))
