# Module not found

## Symptoms
ModuleNotFoundError: No module named 'requests'

## Causes
- The package is not installed
- The package is installed in a different Python environment

## Check
Run: python -m pip show requests

## Fix
1. Activate the correct virtual environment
2. Run: python -m pip install requests