from abc import ABC, abstractmethod
from dataclasses import asdict, astuple, dataclass, field
from typing import Self


@dataclass(kw_only=True, order=True, frozen=True, slots=True)
class User:
    name: str
    email: str
    tags: list[str] = field(default_factory=list[str])
    slug: str = field(init=False)

    def __post_init__(self) -> None:
        # Normalize name and create slug
        normalized_name = self.name.strip().title()
        slugified = normalized_name.lower().replace(" ", "-")

        object.__setattr__(self, "name", normalized_name)
        object.__setattr__(self, "slug", slugified)

    @property
    def domain(self) -> str:
        """Return the domain part of the email address."""
        return self.email.split("@")[-1]

    def contact_card(self) -> str:
        """Return a formatted contact card."""
        return f"{self.name} <{self.email}>"

    @classmethod
    def from_email(cls, email: str) -> Self:
        """Create a User from only an email address."""
        local = email.split("@")[0].replace(".", " ")
        name = local.title()
        return User(name=name, email=email)


@dataclass(kw_only=True)
class Account(ABC):
    owner: str
    base_fee: float

    @property
    @abstractmethod
    def monthly_fee(self) -> float: ...


class FreeAccount(Account):
    @property
    def monthly_fee(self) -> float:
        return 0.0


class PremiumAccount(Account):
    extra_storage_gb: int = 100

    @property
    def monthly_fee(self) -> float:
        return self.base_fee + (self.extra_storage_gb * 0.1)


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
        u1.name = "Charlie"  # assignment should fail
    except Exception as e:
        print("Attempting to reassing u1.name:", e)

    print("\n=== Shallow Immutability ===")
    u1.tags.append("admin")
    print("u1.tags after append:", u1.tags)

    print("\n=== Serialization ===")
    print("asdict(u1):", asdict(u1))
    print("astuple(u1):", astuple(u1))

    print("\n=== Account types ===")
    free = FreeAccount(owner="Alice", base_fee=0)
    premium = PremiumAccount(owner="Bob", base_fee=5)
    print("FreeAccount monthly fee:", free.monthly_fee)
    print("PremiumAccount monthly fee:", premium.monthly_fee)


if __name__ == "__main__":
    main()
