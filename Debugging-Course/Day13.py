Traceback (most recent call last):
  File "app/main.py", line 42, in handle_request          # <-- Start here (your code)
    return parse_payload(data)
  File "app/parser.py", line 18, in parse_payload        # <-- Closest boundary in your code
    return int(data["port"])
  File ".../.venv/Lib/site-packages/lib/helper.py", line 9 # <-- Library noise (usually secondary)
    ...
ValueError: invalid literal for int() with base 10: 'auto' # <-- Root cause clue