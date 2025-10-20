# src/py_playground/hello.py
import argparse

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", "-n", default="Gustavo")
    args = p.parse_args()
    print(f"Hola, {args.name}! ✨")

if __name__ == "__main__":
    main()
