from pay.v1.refund_connect import RefundServiceClient
from pay.v1.refund_pb2 import (
    CreateRefundRequest,
    CreateRefundResponse,
    GetRefundRequest,
    GetRefundResponse,
    ListRefundsRequest,
    ListRefundsResponse,
)

from .options import RequestOptions


class RefundService:
    def __init__(self, client: RefundServiceClient) -> None:
        self._client = client

    async def create(self, req: CreateRefundRequest, options: RequestOptions | None = None) -> CreateRefundResponse:
        headers = {"Idempotency-Key": options.idempotency_key} if options and options.idempotency_key else None
        return await self._client.create_refund(req, headers=headers)

    async def get(self, req: GetRefundRequest) -> GetRefundResponse:
        return await self._client.get_refund(req)

    async def list(self, req: ListRefundsRequest) -> ListRefundsResponse:
        return await self._client.list_refunds(req)
