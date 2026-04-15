from __future__ import annotations

from typing import Literal

from connectrpc.request import RequestContext
from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import CreateSessionRequest, Item, Session
from pay.v1.refund_connect import RefundServiceClient
from pay.v1.refund_pb2 import CreateRefundRequest, Refund
from wallet.v1.account_connect import AccountServiceClient

from .accounts import AccountService
from .deposits import DepositService
from .options import RequestOptions
from .payments import PaymentService
from .refunds import RefundService
from .sessions import SessionService

PRODUCTION_URL = "https://api.toffeepay.com"
SANDBOX_URL = "https://api.sandbox.toffeepay.com"


class _AuthInterceptor:
    def __init__(self, token: str) -> None:
        self._token = token

    async def on_start(self, ctx: RequestContext) -> None:
        ctx.request_headers()["Authorization"] = f"Bearer {self._token}"


class Toffee:
    """Client for the ToffeePay API.

    Usage::

        toffee = Toffee(access_token="your-token")
        session = await toffee.checkout(CreateSessionRequest(
            game_id="game-1",
            user_id="user-1",
            item=Item(title="100 Coins", price=999, currency="USD"),
        ))
    """

    sessions: SessionService
    payments: PaymentService
    refunds: RefundService
    accounts: AccountService
    deposits: DepositService

    def __init__(
        self,
        *,
        access_token: str,
        environment: Literal["production", "sandbox"] = "production",
    ) -> None:
        base_url = SANDBOX_URL if environment == "sandbox" else PRODUCTION_URL
        interceptors = [_AuthInterceptor(access_token)]

        payment_client = PaymentServiceClient(base_url, interceptors=interceptors)
        refund_client = RefundServiceClient(base_url, interceptors=interceptors)
        account_client = AccountServiceClient(base_url, interceptors=interceptors)

        self.sessions = SessionService(payment_client)
        self.payments = PaymentService(payment_client)
        self.refunds = RefundService(refund_client)
        self.accounts = AccountService(account_client)
        self.deposits = DepositService(account_client)
        self._clients = [payment_client, refund_client, account_client]

    async def close(self) -> None:
        """Close the underlying HTTP clients."""
        for client in self._clients:
            await client.close()

    async def __aenter__(self) -> "Toffee":
        return self

    async def __aexit__(self, *_) -> None:
        await self.close()

    async def checkout(
        self,
        *,
        game_id: str,
        user_id: str,
        item: Item,
        return_url: str = "",
        wallet_enabled: bool = False,
        options: RequestOptions | None = None,
    ) -> Session:
        resp = await self.sessions.create(
            CreateSessionRequest(
                game_id=game_id,
                user_id=user_id,
                item=item,
                return_url=return_url,
                wallet_enabled=wallet_enabled,
            ),
            options,
        )
        return resp.session

    async def refund(
        self,
        *,
        payment_id: str,
        reason: str = "",
        options: RequestOptions | None = None,
    ) -> Refund:
        resp = await self.refunds.create(
            CreateRefundRequest(payment_id=payment_id, reason=reason),
            options,
        )
        return resp.refund
