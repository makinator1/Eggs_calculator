import datetime

PRICE_PER_MAPLE = {
    "medium": 7500,
    "large": 8500,
    "extra_large": 9500,
}


def calculate_income(maples_medium_eggs, maples_large_eggs, maples_extra_large_eggs):
    return (
        maples_medium_eggs * PRICE_PER_MAPLE["medium"]
        + maples_large_eggs * PRICE_PER_MAPLE["large"]
        + maples_extra_large_eggs * PRICE_PER_MAPLE["extra_large"]
    )


def calculate_maples(eggs):
    maples = eggs // 30
    resto = eggs % 30
    return maples, resto


def read_last_egg_totals(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return 0, 0, 0

    if not lines:
        return 0, 0, 0

    last_line = lines[-1]
    parts = [part.strip() for part in last_line.split(",")]
    if len(parts) < 3:
        return 0, 0, 0

    return int(parts[0]), int(parts[1]), int(parts[2])


print("Welcome to the Egg Collection App!")
print(f"Register the eggs collected today {datetime.date.today()}")
medium_eggs = int(input("Enter the number of medium eggs: "))
large_eggs = int(input("Enter the number of large eggs: "))
extra_large_eggs = int(input("Enter the number of extra large eggs: "))

last_medium, last_large, last_extra_large = read_last_egg_totals("data.txt")
medium_eggs += last_medium
large_eggs += last_large
extra_large_eggs += last_extra_large

medium_maples, medium_resto = calculate_maples(medium_eggs)
large_maples, large_resto = calculate_maples(large_eggs)
extra_large_maples, extra_large_resto = calculate_maples(extra_large_eggs)

total_income = calculate_income(medium_maples, large_maples, extra_large_maples)

with open("data.txt", "a", encoding="utf-8") as f:
    f.write(
        f"{medium_resto},{large_resto},{extra_large_resto},{medium_maples},{large_maples},{extra_large_maples},${total_income}\n"
    )

print(f"\nSummary of eggs to sell {datetime.date.today()}: ")
print(f"Total eggs collected today: {medium_eggs + large_eggs + extra_large_eggs}")
print(f"Total inventary of maples to sell: {medium_maples + large_maples + extra_large_maples}")
print(f"                        medium: {medium_maples} maples")
print(f"                        large: {large_maples} maples")
print(f"                        extra large: {extra_large_maples} maples")


print(f"Total probably income generated: ${total_income}")

