from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import (
    GetPaymentRequest,
    GetPaymentResponse,
    CompletePaymentRequest,
    CompletePaymentResponse,
    CancelPaymentRequest,
    CancelPaymentResponse,
    ListPaymentsRequest,
    ListPaymentsResponse,
)


class PaymentService:
    def __init__(self, client: PaymentServiceClient) -> None:
        self._client = client

    async def get(self, req: GetPaymentRequest) -> GetPaymentResponse:
        return await self._client.get_payment(req)

    async def list(self, req: ListPaymentsRequest) -> ListPaymentsResponse:
        return await self._client.list_payments(req)

    async def complete(self, req: CompletePaymentRequest) -> CompletePaymentResponse:
        return await self._client.complete_payment(req)

    async def cancel(self, req: CancelPaymentRequest) -> CancelPaymentResponse:
        return await self._client.cancel_payment(req)
