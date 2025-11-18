import os


def main():
    print(f"Hello {os.getenv('USER_NAME')}")


if __name__ == "__main__":
    main()
