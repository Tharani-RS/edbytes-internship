"""Self-check for converter.py.

Run:  python check_converter.py      (Windows: py -3 check_converter.py)
It imports your three functions and compares them with known values.
Do not edit the expected values to make a check pass.
"""
import contextlib
import io
import math

import converter

CHECKS = [
    ("100 C to F", converter.celsius_to_fahrenheit, 100, 212.0),
    ("-40 C to F", converter.celsius_to_fahrenheit, -40, -40.0),
    ("0 C to F", converter.celsius_to_fahrenheit, 0, 32.0),
    ("10 km to miles", converter.km_to_miles, 10, 6.21371),
    ("0 km to miles", converter.km_to_miles, 0, 0.0),
    ("5 kg to pounds", converter.kg_to_pounds, 5, 11.0231),
]

passed = 0
for name, convert, given, expected in CHECKS:
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        result = convert(given)
    is_number = isinstance(result, (int, float)) and not isinstance(result, bool)
    ok = is_number and math.isclose(result, expected, abs_tol=0.001)
    note = ""
    if captured.getvalue():
        ok = False
        note = "  (the function printed text; return the value instead)"
    print("PASS" if ok else "FAIL", name, "->", repr(result), note)
    passed += ok

print(f"{passed} of {len(CHECKS)} checks passed.")
if passed < len(CHECKS):
    print("Finish the TODOs in converter.py, then run this file again.")
