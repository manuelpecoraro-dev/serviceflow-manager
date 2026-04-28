import sys


def input_password(prompt: str = "Password: ") -> str:
    if sys.platform.startswith("win"):
        return input_password_windows(prompt)

    from getpass import getpass
    return getpass(prompt)


def input_password_windows(prompt: str) -> str:
    import msvcrt

    print(prompt, end="", flush=True)

    password_chars = []

    while True:
        char = msvcrt.getwch()

        if char in ("\r", "\n"):
            print()
            return "".join(password_chars)

        if char == "\003":
            raise KeyboardInterrupt

        if char == "\b":
            if password_chars:
                password_chars.pop()
                print("\b \b", end="", flush=True)
            continue

        if char in ("\x00", "\xe0"):
            msvcrt.getwch()
            continue

        password_chars.append(char)
        print("*", end="", flush=True)