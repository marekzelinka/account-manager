from dataclasses import dataclass
from typing import Self


@dataclass(kw_only=True, order=True, frozen=True)
class User:
    name: str
    email: str

    @classmethod
    def from_email(cls, email: str) -> Self:
        """Create a User from only an email address."""
        local = email.split("@")[0].replace(".", " ")
        name = local.title()
        return User(name=name, email=email)


def main() -> None:
    print("\n=== Creating Users ===")
    u1 = User(name="alice", email="alice@acme.com")
    u2 = User(name="bob", email="bob@acme.com")
    print("u1:", u1)
    print("u2:", u2)

    print("\n=== Creating users from emails ===")
    u3 = User.from_email("john@acme.com")
    print("u3:", u3)

    print("\n=== Comparing users ===")
    print("u1 < u2:", u1 < u2)
    print("sorted:", sorted([u2, u1, u3]))

    print("\n=== Frozen dataclasses ===")
    try:
        u1.name = "Charlie"  # Assigment should fail
    except Exception as e:
        print("Attempting to reassing u1.name:", e)


if __name__ == "__main__":
    main()
