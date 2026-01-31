from dataclasses import dataclass


@dataclass
class User:
    name: str
    email: str


def main() -> None:
    print("\n=== Creating Users ===")
    u1 = User(name="alice", email="alice@gmail.com")
    u2 = User("bob", "bob@gmail.com")
    print("u1:", u1)
    print("u2:", u2)


if __name__ == "__main__":
    main()
