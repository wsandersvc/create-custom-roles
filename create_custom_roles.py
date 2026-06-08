from dataclasses import dataclass, field, asdict
from typing import List
import json
import csv
from veracode_api_py.identity import Roles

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


def load_roles_from_json(file_path: str) -> List[VeracodeRole]:
    """Load roles from a JSON file and instantiate VeracodeRole objects."""
    with open(file_path, 'r') as f:
        data = json.load(f)

    roles = []
    for role_data in data.get('roles', []):
        # Parse permissions
        permissions = [
            Permission(
                permission_id=p['permission_id'],
                permission_name=p['permission_name'],
                permission_description=p['permission_description'],
                permission_types=p.get('permission_types', [])
            )
            for p in role_data.get('permissions', [])
        ]

        # Parse child roles
        child_roles = [
            ChildRole(role_description=cr['role_description'])
            for cr in role_data.get('child_roles', [])
        ]

        # Create VeracodeRole with provided fields, falling back to defaults
        role = VeracodeRole(
            role_name=role_data['role_name'],
            role_description=role_data['role_description'],
            team_admin_manageable=role_data.get('team_admin_manageable', False),
            jit_assignable=role_data.get('jit_assignable', True),
            jit_assignable_default=role_data.get('jit_assignable_default', True),
            is_api=role_data.get('is_api', False),
            ignore_team_restrictions=role_data.get('ignore_team_restrictions', False),
            permissions=permissions,
            child_roles=child_roles
        )
        roles.append(role)

    return roles


def load_roles_from_csv(file_path: str) -> List[VeracodeRole]:
    """Load roles from a CSV file and instantiate VeracodeRole objects.

    Expected CSV columns: role_name, role_description, team_admin_manageable,
    jit_assignable, jit_assignable_default, is_api, ignore_team_restrictions
    (permissions and child_roles not supported in CSV format).
    """
    roles = []
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            role = VeracodeRole(
                role_name=row['role_name'],
                role_description=row['role_description'],
                team_admin_manageable=row.get('team_admin_manageable', 'false').lower() == 'true',
                jit_assignable=row.get('jit_assignable', 'true').lower() == 'true',
                jit_assignable_default=row.get('jit_assignable_default', 'true').lower() == 'true',
                is_api=row.get('is_api', 'false').lower() == 'true',
                ignore_team_restrictions=row.get('ignore_team_restrictions', 'false').lower() == 'true'
            )
            roles.append(role)

    return roles

def main():
    roles = load_roles_from_json("role_definitions.json")
    for role in roles:
        try:
            Roles().create(
                role_name=role.role_name,
                role_description= role.role_description,
                is_api=role.is_api,
                jit_assignable=role.jit_assignable,
                jit_assignable_default=role.jit_assignable_default,
                permissions=[p.to_dict() for p in role.permissions],
                child_roles=[cr.to_dict() for cr in role.child_roles]
            )
            print(f"Role {role.role_name} created successfully")
        except Exception as e:
            print(f"ERROR when creating role {role.role_name} {e}")
        finally:
            print("--------------------------------------")

    print(roles)
    pass

if __name__ == "__main__":
    main()