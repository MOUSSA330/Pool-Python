import importlib.util
import sys

# sys.path = ["."]
missing_deps = []


def check_dependency(package_name, description):
    """
    Checks if a Python package is installed without crashing.
    If found, it imports the module to retrieve its version.
    """
    # Checks if the package exists in the system paths without loading it
    info = importlib.util.find_spec(package_name)
    if info:
        # Dynamically imports the package so we can access its
        #  attributes (like __version__)
        modul = importlib.import_module(package_name)
        print(f"{package_name} ({modul.__version__}) [OK] - {description}")
    else:
        print(f"[MISSING] {package_name} - Install required")
        missing_deps.append(package_name)


def analyze_matrix_data():
    """
    Performs data analysis using NumPy and Pandas,
    and generates a visualization plot using Matplotlib.
    """
    print("Analyzing Matrix data...")

    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    data = np.random.randn(1000)  # randn its a random numbers
    # here we take a list inside it 1000 numbres it's be small range 'foalt'.
    df = pd.DataFrame({"matrix_signal": data})

    print(f"Processing {len(df)} data points...")
    mean_value = df["matrix_signal"].mean()  # avrg of in 100 numbes colom
    print("Generating visualization...")

    plt.figure()  # we open new draw for drawing it
    plt.plot(df["matrix_signal"])
    plt.title(f"Matrix Signal (mean={mean_value:.2f})")  # the title of image
    plt.xlabel("Index")  # abouv the image
    plt.ylabel("Signal Value")
    plt.savefig("matrix_analysis.png")  # name of image

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def main():
    """
    Main entry point of the program.
    Manages dependency checks and triggers data analysis.
    """
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    check_dependency("pandas", "Data manipulation ready")
    check_dependency("requests", "Network access ready")
    check_dependency("matplotlib", "Visualization ready")

    if missing_deps:
        print("\n[ERROR] Some dependencies are missing!")
        print(f"Missing: {', '.join(missing_deps)}")
        print("\nPlease install missing dependencies.")
        print("Using pip:")
        print("pip install -r requirements.txt")
        print("Using Poetry:")
        print("poetry install")
        sys.exit(1)

    print()
    analyze_matrix_data()


if __name__ == "__main__":
    main()
