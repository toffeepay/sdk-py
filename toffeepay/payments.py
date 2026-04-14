import toffeepay._gen  # noqa: F401 — registers _gen on sys.path

from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import (
    GetPaymentRequest,
    CompletePaymentRequest,
    CancelPaymentRequest,
    ListPaymentsRequest,
    Payment,
    ListPaymentsResponse,
)


class PaymentService:
    def __init__(self, client: PaymentServiceClient) -> None:
        self._client = client

    async def get(self, id: str) -> Payment:
        resp = await self._client.get_payment(GetPaymentRequest(id=id))
        return resp.payment

    async def list(self, req: ListPaymentsRequest) -> ListPaymentsResponse:
        return await self._client.list_payments(req)

    async def complete(self, id: str) -> None:
        await self._client.complete_payment(CompletePaymentRequest(id=id))

    async def cancel(self, id: str) -> None:
        await self._client.cancel_payment(CancelPaymentRequest(id=id))
