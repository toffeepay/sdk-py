from wallet.v1.account_connect import AccountServiceClient
from wallet.v1.account_pb2 import (
    GetDepositRequest,
    GetDepositResponse,
    ListDepositsRequest,
    ListDepositsResponse,
)


class DepositService:
    def __init__(self, client: AccountServiceClient) -> None:
        self._client = client

    async def get(self, req: GetDepositRequest) -> GetDepositResponse:
        return await self._client.get_deposit(req)

    async def list(self, req: ListDepositsRequest) -> ListDepositsResponse:
        return await self._client.list_deposits(req)
