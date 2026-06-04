from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class Permission:
    permission_id: str
    permission_name: str
    permission_description: str
    permission_types: List[str] = field(default_factory=list)

    def to_dict(self):
        result = asdict(self)
        return result


@dataclass
class ChildRole:
    role_description: str

    def to_dict(self):
        result = asdict(self)
        return result


@dataclass
class VeracodeRole:
    role_name: str
    role_description: str