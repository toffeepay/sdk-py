import toffeepay._gen  # noqa: F401 — registers _gen on sys.path

from wallet.v1.account_connect import AccountServiceClient
from wallet.v1.account_pb2 import (
    GetDepositRequest,
    ListDepositsRequest,
    Deposit,
    ListDepositsResponse,
)


class DepositService:
    def __init__(self, client: AccountServiceClient) -> None:
        self._client = client

    async def get(self, id: str) -> Deposit:
        resp = await self._client.get_deposit(GetDepositRequest(id=id))
        return resp.deposit

    async def list(self, req: ListDepositsRequest) -> ListDepositsResponse:
        return await self._client.list_deposits(req)
