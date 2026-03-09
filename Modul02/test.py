import sys


def sum():
    try:
        print(2 / 0)
        raise Exception()
    except Exception as e:
        print(e)


sum()
