def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda p: p["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return (filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "* " + s + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_e = max(mages, key=lambda m: m["power"])["power"]
    min_e = min(mages, key=lambda m: m["power"])["power"]
    sum_e = sum(m["power"] for m in mages)
    len_e = len(mages)

    return {
        "max_power": max_e,
        "min_power": min_e,
        "avg_power": round(sum_e / len_e, 5)
    }


if __name__ == "__main__":

    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"}
    ]
    a = power_filter(artifacts, 3)
    print(type(a))
    print(a)
    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")

    sorted_artifacts = artifact_sorter(artifacts)

    a1 = sorted_artifacts[0]
    a2 = sorted_artifacts[1]

    print(f"{a1['name']} ({a1['power']} power) comes before "
          f"{a2['name']} ({a2['power']} power)")

    print("\nTesting spell transformer...")

    transformed = spell_transformer(spells)

    print(" ".join(transformed))
