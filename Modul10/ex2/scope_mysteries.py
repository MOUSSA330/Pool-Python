from typing import Callable, Any

def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count = count + 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    def generator(data: int) -> int:
        # nonlocal initial_power
        # initial_power is immutable
        print(initial_power)
        # return initial_power
    return generator


def enchantment_factory(enchantment_type: str) -> Callable:
    def factory(data: str) -> str:
        return f"{enchantment_type} {data}"
    return factory


def memory_vault() -> dict[str, Callable]:
    memory = {}
    # memory is a Mutable.

    def store(key: str, value: str) -> None:
        memory[key] = value

    def recall(key: str) -> Any:
        if key in memory:
            return memory[key]
        else:
            return "Memory not found"
        # so store and  recall the have a same scoop.
        # i mains two functios ther have refrencses to one Cell -> closure.
        # becuas we can acsses to Memory from defrence fucntions.
    return {"store": store, "recall": recall}


if __name__ == "__main__":

    try:
        print("Testing mage counter...")
        counter = mage_counter()
        for a in range(1, 4):
            print(f"Call {a}: {counter()}")

        print("\nTesting enchantment factory...")

        factory = enchantment_factory("Flaming")
        print(factory("Sword"))
        factory = enchantment_factory("Frozen")
        print(factory("Shield"))
    except Exception as e:
        print(e)

# -----------------------------------------
    # fireball = spell_accumulator(100)

    # print(fireball(20))
    # print(fireball(30))
    # ==========================
    # hello = memory_vault()

    # hello["store"]("name", "moussa")
    # hello["store"]("here", "king")

    # a = hello["recall"]("name")
    # print(a)
    # b = hello["recall"]("here")
    # print(b)
    # c = hello["recall"]("sey")
    # print(c)
# mli python3 kaichouf wahed fucntion ineer kathtaj variable
# men fucntion li outer kadir had lkhoutwat
# makathtech variabl f stack hitach stack kiatmseh
# kia9ed wahed Cell Object f Heap
# ou inener kiakon 3ando wahed refrence lhadak
# sando9 Cell li kansmiwha -->> closure
