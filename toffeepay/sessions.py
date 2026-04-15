from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import (
    CreateSessionRequest,
    CreateSessionResponse,
    GetSessionRequest,
    GetSessionResponse,
    CancelSessionRequest,
    CancelSessionResponse,
    GetSessionStatusRequest,
    GetSessionStatusResponse,
    ListSessionsRequest,
    ListSessionsResponse,
)

from .options import RequestOptions


class SessionService:
    def __init__(self, client: PaymentServiceClient) -> None:
        self._client = client

    async def create(self, req: CreateSessionRequest, options: RequestOptions | None = None) -> CreateSessionResponse:
        headers = {"Idempotency-Key": options.idempotency_key} if options and options.idempotency_key else None
        return await self._client.create_session(req, headers=headers)

    async def get(self, req: GetSessionRequest) -> GetSessionResponse:
        return await self._client.get_session(req)

    async def status(self, req: GetSessionStatusRequest) -> GetSessionStatusResponse:
        return await self._client.get_session_status(req)

    async def list(self, req: ListSessionsRequest) -> ListSessionsResponse:
        return await self._client.list_sessions(req)

    async def cancel(self, req: CancelSessionRequest) -> CancelSessionResponse:
        return await self._client.cancel_session(req)
