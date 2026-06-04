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
    team_admin_manageable: bool = False
    jit_assignable: bool = True
    jit_assignable_default: bool = True
    is_api: bool = False
    ignore_team_restrictions: bool = False
    permissions: List[Permission] = field(default_factory=list)
    child_roles: List[ChildRole] = field(default_factory=list)

    def to_dict(self):
        result = asdict(self)
        result['permissions'] = [p.to_dict() for p in self.permissions]
        result['child_roles'] = [cr.to_dict() for cr in self.child_roles]
        return result