from dataclasses import dataclass, field
from typing import Optional

@dataclass
class ConnectionConfig:
    host: str = ''
    port: Optional[int] = None
    database: str = ''
    username: str = field(default='', repr=False)
    password: str = field(default='', repr=False)
    schema: str = ''
    min_pool_size: int = 1
    max_pool_size: int = 5
    command_timeout: float = 60.0
    max_inactive_connection_lifetime: float = 3600.0