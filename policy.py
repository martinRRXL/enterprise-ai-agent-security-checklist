"""Illustrative local deny-by-default policy; NOT a production authorization system."""
from dataclasses import dataclass
from typing import FrozenSet, Mapping, Tuple


@dataclass(frozen=True)
class Connection:
    operations: FrozenSet[str]
    resources: FrozenSet[str]
    destinations: FrozenSet[str]


@dataclass(frozen=True)
class Request:
    principal: str
    operation: str
    resource: str
    destination: str


def authorize(request: Request, connections: Mapping[str, Connection],
              source_permissions: Mapping[str, FrozenSet[Tuple[str, str]]]) -> bool:
    """Evaluate both configured connection scope and current simulated source grants."""
    connection = connections.get(request.principal)
    if connection is None:
        return False
    # Credentials are not exposed through this interface; only these operations exist.
    if request.operation not in {"read", "write"}:
        return False
    return (
        request.operation in connection.operations
        and request.resource in connection.resources
        and request.destination in connection.destinations
        and (request.operation, request.resource) in source_permissions.get(
            request.principal, frozenset()
        )
    )
