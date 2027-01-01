import aetherlog.cli

print(aetherlog.cli.__doc__)
assert "aetherlog query --container" in aetherlog.cli.__doc__
print("SUCCESS")
