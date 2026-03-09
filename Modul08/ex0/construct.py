import sys
import os
import site


def check_matrix():
    """ check if we are work inside Virtual Environment or no"""
    # Check if Python is running inside a virtual environment
    # If sys.prefix == sys.base_prefix --> global environment
    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        # if you still outsid env you just run the progaramme by intertpter
        # outside env
        env = os.environ.get('VIRTUAL_ENV')
        if env is None:
            print("Virtual Environment: None detected\n")
            print("WARNING: You're in the global environment!")
            print("The machines can see everything you install.\n")
        else:
            print(f"Virtual Environment: {os.path.basename(env)}")
            # this "os.path.basename(env)" for take name of env base
        print("To enter the construct, run:")
        print("python3 -m venv matrix_env --without-pip")
        print("source matrix_env/bin/activate.fish")
        print("matrix_env")
        print("Scripts")
        print("activate    # On Windows\n")

        print("Then run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        env = os.environ.get('VIRTUAL_ENV')
        if env:
            print(f"Virtual Environment: {os.path.basename(env)}")
            print(f"Environment Path: {env}\n")
        else:
            print("Virtual Environment: None detected\n")

        print("SUCCESS: You're in an isolated environment!")
        print(
            "Safe to install packages without affecting the global system.\n")
        print("Package installation path:")
        # this fot take paths of any backages you was install with 'pip'
        print(site.getsitepackages()[0])


if __name__ == "__main__":
    check_matrix()
