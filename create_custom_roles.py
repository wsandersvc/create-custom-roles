from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any


@dataclass
class Permission:
    permission_id: str
    permission_name: str
    permission_description: str
    permission_types: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        result = asdict(self)
        return result


@dataclass
class VeracodeRole:
    role_name: str
    role_description: str