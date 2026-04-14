import toffeepay._gen  # noqa: F401 — registers _gen on sys.path

from pay.v1.refund_connect import RefundServiceClient
from pay.v1.refund_pb2 import (
    CreateRefundRequest,
    GetRefundRequest,
    ListRefundsRequest,
    Refund,
    ListRefundsResponse,
)

from .options import RequestOptions


class RefundService:
    def __init__(self, client: RefundServiceClient) -> None:
        self._client = client

    async def create(self, req: CreateRefundRequest, options: RequestOptions | None = None) -> Refund:
        headers = {"Idempotency-Key": options.idempotency_key} if options and options.idempotency_key else None
        resp = await self._client.create_refund(req, headers=headers)
        return resp.refund

    async def get(self, id: str) -> Refund:
        resp = await self._client.get_refund(GetRefundRequest(id=id))
        return resp.refund

    async def list(self, req: ListRefundsRequest) -> ListRefundsResponse:
        return await self._client.list_refunds(req)
