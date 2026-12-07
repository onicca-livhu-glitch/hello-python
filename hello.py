# GREETING
#print("Hello, World!")

def greet(recipient: str = "World") -> str:
    message = f"Hello, {recipient}!"
    breakpoint()
    return message


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
