import importlib.metadata
import sys


def find_version(package: str) -> str:
    return importlib.metadata.version(package)


def main() -> None:
    uninstalled = []

    try:
        import numpy as np
    except ModuleNotFoundError:
        uninstalled.append("numpy")

    try:
        import pandas as pd
    except ModuleNotFoundError:
        uninstalled.append("pandas")

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        uninstalled.append("matplotlib")

    if uninstalled:
        for dep in uninstalled:
            print(f"[ERROR] {dep} not installed")
        print("\nInstall with:")
        print("pip install -r requirements.txt\n\nor\n\npoetry install")
        sys.exit(1)

    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    dep_dic = {
        "numpy": "Numerical computation ready",
        "pandas": "Data manipulation ready",
        "matplotlib": "Visualization ready"
    }
    for x in dep_dic:
        res = find_version(x)
        print(f"[OK] {x} {res} - {dep_dic[x]}")
    
    print("Analyzing Matrix Data...")
    data = np.random.randint(0, 100, 1000)

    print("Processing 1000 data points...")
    df = pd.DataFrame({
        "signal": data
    })
    print(df.describe())

    print("Generating visualization...")
    plt.plot(df["signal"])

    print("Analysis complete!")
    plt.savefig("matrix_analysis.png")
    print("Results saved to: matrix_analysis.png")
    plt.close()


if __name__ == "__main__":
    main()
