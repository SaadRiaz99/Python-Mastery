print("Saad Bin Riaz")
from getpass import getpass

password = getpass("Enter password: ")

masked_password = "*" * len(password)

print("Masked password:", masked_password)