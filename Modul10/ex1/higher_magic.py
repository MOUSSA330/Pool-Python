from typing import Callable, Any


def spell_combiner(spell1: callable, spell2: Callable) -> Callable:
    def spell_power(*data: Any, **kwargs: Any) -> tuple[Any]:
        res1 = spell1(*data, **kwargs)
        res2 = spell2(*data, **kwargs)
        return (res1, res2)

    return spell_power


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(*args: Any, **kwargs: Any) -> Callable:
        return base_spell(*args, **kwargs) * multiplier
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional(*args: Any, **kwargs: Any):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"
    return conditional


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(*args: Any, **kwargs: Any) -> list:
        results = []
        for s in spells:
            results.append(s(*args, **kwargs))
        return results
    return sequence


if __name__ == "__main__":

    def fireball(target: Any) -> str:
        return f"Fireball hits {target}"

    def heal(target: Any) -> str:
        return f"Heals {target}"
# -----------------------------------------

    def get_damage(x: Any) -> Any:
        return x

    def is_dragon(target: Any) -> bool:
        return target == "Dragon"
# ----------------------------------------

    print("Testing spell combiner...")

    combined = spell_combiner(fireball, heal)
    print(type(combined))

    res = combined("Dragon")
    print(f"Combined spell result: {res[0]}, {res[1]}")

    print("\nTesting power amplifier...")

    mega_fireball = power_amplifier(get_damage, 3)
    print(f"Original: 10, Amplified: {mega_fireball(10)}")

# -------------------------------------------------
    # print("\nTesting conditional caster...")
    # dragon_spell = conditional_caster(is_dragon, fireball)
    # print(f"Casting on Dragon: {dragon_spell('Dragon')}")

    # print(f"Casting on Slime: {dragon_spell('Slime')}")

    # combo_spell = spell_sequence([fireball, heal])
    # lst = combo_spell(10)
    # print(lst)

# donc ay haja tsiftat ghadi tajme f tuple
# mli kandiro * f define dail funciton
# ou mli kandiro * f call dail l function
# hadok data katfre9 ila kanet tuple katmechi mfar9aou
# OU ila kanet dict kiamchi key ou vlue ka
# element

# hna call dail func unpacking -> khoud hadok les elemnt wahed b wahed
# hna defin dail func packing -> jme3 ga3 data ou dirha f tuple wla dict
