import yaml

with open('.pre-commit-config.yaml') as f:
    data = yaml.safe_load(f)
print('Loaded', data)

