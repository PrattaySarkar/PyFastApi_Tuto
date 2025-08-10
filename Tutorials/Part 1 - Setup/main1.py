import importlib.util

# Check for Package "Requests".

package_name = "requests"
spec = importlib.util.find_spec(package_name)

print("Verifying Package Name: ", package_name)

if spec is None:
    print(f"\n|+- '{package_name}' is Not installed.")
else:
    print(f"\n|+- '{package_name}' is installed.")

# Check for Package "Uvicorn".

package_name = "uvicorn"
spec = importlib.util.find_spec(package_name)

print("\nVerifying Package Name: ", package_name)

if spec is None:
    print(f"\n|+- '{package_name}' is Not installed.")
else:
    print(f"\n|+- '{package_name}' is installed.")

