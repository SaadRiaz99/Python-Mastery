"""Lab 3: Password Security and Authentication (IS LAB MANUAL SZ.pdf)."""

password = input('Enter Password: ')
if len(password) >= 8:
    print('Strong Password')
else:
    print('Weak Password')
