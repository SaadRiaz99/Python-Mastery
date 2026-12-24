"""Lab 11: Digital Signatures (IS LAB MANUAL SZ.pdf)."""

import hashlib

msg = 'Hello'
print(hashlib.sha256(msg.encode()).hexdigest())
