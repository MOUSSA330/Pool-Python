from typing import Callable, Any
from time import perf_counter
from functools import wraps


def spell_timer(func: Callable) -> Callable:
    # @wraps(func)
    def inner(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = perf_counter()
        res = func(*args, **kwargs)
        end = perf_counter()
        print(f"Spell completed in {end - start:.10f} seconds")
        print(inner.__name__)
        return res
    return inner


def power_validator(min_power: int) -> Callable:
    def my_docerater(func: Callable) -> Callable:
        @wraps(func)
        def inner(*args: Any, **kwarg: Any) -> Any:
            if args[2] >= min_power:
                return func(*args, **kwarg)
            else:
                return "Insufficient power for this spell"
        return inner
    return my_docerater


def retry_spell(max_attempts: int) -> Callable:
    def my_docerater(func: Callable) -> Callable:
        @wraps(func)
        def inner(*args: Any, **kwarg: Any) -> Any:
            for a in range(1, max_attempts):
                try:
                    return func(*args, **kwarg)
                except Exception:
                    pass
            return f"Spell casting failed after {max_attempts} attempts"
        return inner
    return my_docerater


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        for i in name:
            if not i.isalpha() and not i.isspace():
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    @spell_timer
    def fireball() -> str:
        return "Fireball cast!"

    print("Testing spell timer...")
    print(f"Result: {fireball()}")

    print("\nTesting MageGuild...")
    mage = MageGuild()
    print(mage.validate_mage_name("hello word"))
    print(mage.validate_mage_name("hello word 001"))

    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("Lightning", 9))


# ---------------------------------

    # @power_validator(5)
    # def test(x):
    #     return x

    # print(test(3))

    # @retry_spell(5)
    # def test(a):
    #     return "asvas"

    # print(test(4))
