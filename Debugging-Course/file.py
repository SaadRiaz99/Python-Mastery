import pathlib as pl

path = pl.Path(__file__).parent / "notes.txt"
# with path.open("r", encoding="utf-8") as file:
#     content = file.read()

# # print(content) 
# # s isinstance    
# def apply_tax(amount, rate):
#     if rate < 0:
#         raise ValueError("Tax rate cannot be negative.")
#     total = amount + amount * rate
#     assert total >= amount, "Total must not be less than base amount."
#     return total
# print(apply_tax(100, 0.1))  # Trap 1: assertion failure

# # logging
# import logging

# logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
# logging.info("Program started")
# logging.warning("Low memory")
# logging.error("File not found")
# logging.critical("System failure")   # Dikhega

file_name = "notes.txt"
#Day-06 Mock Test
def read_non_empty_lines(path):
    try:
        with path.open("r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        with path.open("w", encoding="utf-8") as f:
            pass
        raise FileNotFoundError(f"File not found: {path}")
    
        lines = [line.strip() for line in f if line.strip()]
    assert len(lines) > 0, "File has no non-empty lines"
    return lines

read_non_empty_lines("notes.txt")  # Trap 2: assertion failure