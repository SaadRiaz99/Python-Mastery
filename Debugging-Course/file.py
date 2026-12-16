import pathlib as pl

path = pl.Path(__file__).parent / "notes.txt"
with path.open("r", encoding="utf-8") as file:
    content = file.read()

print(content) 
# s isinstance    
def apply_tax(amount, rate):
    if rate < 0:
        raise ValueError("Tax rate cannot be negative.")
    total = amount + amount * rate
    assert total >= amount, "Total must not be less than base amount."
    return total