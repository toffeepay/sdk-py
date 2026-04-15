from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from connectrpc.request import RequestContext
from pay.v1.payment_connect import PaymentServiceClient
from pay.v1.payment_pb2 import CreateSessionRequest, Session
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
        return None

    async def on_end(self, token: None, ctx: RequestContext, error: Exception | None) -> None:
        pass


@dataclass
class Config:
    """Configuration for the ToffeePay client."""

    access_token: str
    """Bearer token for authenticating with the ToffeePay API."""

    environment: Literal["production", "sandbox"] = "production"
    """Selects between production and sandbox. Defaults to production."""


class Toffee:
    """Client for the ToffeePay API.

    Usage::

        client = Toffee(Config(access_token="your-token"))
        session = await client.checkout(CreateSessionRequest(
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

    def __init__(self, cfg: Config) -> None:
        base_url = SANDBOX_URL if cfg.environment == "sandbox" else PRODUCTION_URL
        interceptors = [_AuthInterceptor(cfg.access_token)]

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

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        await self.close()


    async def checkout(self, req: CreateSessionRequest, options: RequestOptions | None = None) -> Session:
        """Convenience method: creates a payment session."""
        return await self.sessions.create(req, options)

    async def refund(self, req: CreateRefundRequest, options: RequestOptions | None = None) -> Refund:
        """Convenience method: creates a refund."""
        return await self.refunds.create(req, options)
