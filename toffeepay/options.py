from dataclasses import dataclass


@dataclass
class RequestOptions:
    idempotency_key: str = ""
