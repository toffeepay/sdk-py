from wallet.v1.account_connect import AccountServiceClient
from wallet.v1.account_pb2 import (
    GetAccountRequest,
    GetAccountResponse,
    ListAccountsRequest,
    ListAccountsResponse,
)


class AccountService:
    def __init__(self, client: AccountServiceClient) -> None:
        self._client = client

    async def get(self, req: GetAccountRequest) -> GetAccountResponse:
        return await self._client.get_account(req)

    async def list(self, req: ListAccountsRequest) -> ListAccountsResponse:
        return await self._client.list_accounts(req)
