import toffeepay._gen  # noqa: F401 — registers _gen on sys.path

from wallet.v1.account_connect import AccountServiceClient
from wallet.v1.account_pb2 import (
    GetAccountRequest,
    ListAccountsRequest,
    Account,
    ListAccountsResponse,
)


class AccountService:
    def __init__(self, client: AccountServiceClient) -> None:
        self._client = client

    async def get(self, id: str) -> Account:
        resp = await self._client.get_account(GetAccountRequest(id=id))
        return resp.account

    async def list(self, req: ListAccountsRequest) -> ListAccountsResponse:
        return await self._client.list_accounts(req)
