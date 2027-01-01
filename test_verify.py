from aetherlog.filter import filter_by_severity

try:
    filter_by_severity(["log"], "trace")
    print("FAIL: No exception raised")
except ValueError as e:
    print(f"PASS: ValueError raised with message: {e}")