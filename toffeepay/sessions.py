import toffeepay._gen  # noqa: F401 — registers _gen on sys.path

from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import (
    CreateSessionRequest,
    GetSessionRequest,
    CancelSessionRequest,
    GetSessionStatusRequest,
    ListSessionsRequest,
    Session,
    GetSessionStatusResponse,
    ListSessionsResponse,
)

from .options import RequestOptions


class SessionService:
    def __init__(self, client: PaymentServiceClient) -> None:
        self._client = client

    async def create(self, req: CreateSessionRequest, options: RequestOptions | None = None) -> Session:
        headers = {"Idempotency-Key": options.idempotency_key} if options and options.idempotency_key else None
        resp = await self._client.create_session(req, headers=headers)
        return resp.session

    async def get(self, id: str) -> Session:
        resp = await self._client.get_session(GetSessionRequest(id=id))
        return resp.session

    async def status(self, id: str) -> GetSessionStatusResponse:
        return await self._client.get_session_status(GetSessionStatusRequest(id=id))

    async def list(self, req: ListSessionsRequest) -> ListSessionsResponse:
        return await self._client.list_sessions(req)

    async def cancel(self, id: str) -> None:
        await self._client.cancel_session(CancelSessionRequest(id=id))
