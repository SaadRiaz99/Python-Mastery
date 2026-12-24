"""Lab 11: Digital Signatures (IS LAB MANUAL SZ.pdf)."""

import hashlib

msg = 'Saad Bin Riaz'
print(hashlib.sha256(msg.encode()).hexdigest())
