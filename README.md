# toffeepay-sdk

ToffeePay Python SDK.

## Install

```bash
pip install toffeepay-sdk
```

## Usage

```python
from toffeepay import Toffee, Item

toffee = Toffee(access_token="your-access-token")

# Checkout — returns Session directly
session = await toffee.checkout(
    game_id="your-game-id",
    user_id="user-id",
    item=Item(title="Gem Pack 50", price=100, currency="USD"),
    return_url="https://example.com/return",
)
print(session.url)  # redirect the user here

# Refund — returns Refund directly
refund = await toffee.refund(payment_id="pay_123")
```

### Idempotency

```python
from toffeepay import RequestOptions

session = await toffee.checkout(
    game_id="game-1",
    user_id="user-1",
    item=Item(title="Gem Pack 50", price=100, currency="USD"),
    options=RequestOptions(idempotency_key="unique-key-123"),
)

refund = await toffee.refund(
    payment_id="pay_123",
    options=RequestOptions(idempotency_key="refund-key-456"),
)
```

### Sandbox

```python
toffee = Toffee(access_token="your-sandbox-token", environment="sandbox")
```

### Context manager

```python
async with Toffee(access_token="your-access-token") as toffee:
    session = await toffee.checkout(...)
```

## Resources

All resource methods accept request objects and return response objects.

### Sessions

```python
from toffeepay import (
    CreateSessionRequest, GetSessionRequest, GetSessionStatusRequest,
    ListSessionsRequest, CancelSessionRequest,
)

resp = await toffee.sessions.create(CreateSessionRequest(...))   # CreateSessionResponse
resp = await toffee.sessions.get(GetSessionRequest(id="sess_123"))          # GetSessionResponse
resp = await toffee.sessions.status(GetSessionStatusRequest(id="sess_123")) # GetSessionStatusResponse
resp = await toffee.sessions.list(ListSessionsRequest(game_id="game_1"))    # ListSessionsResponse
resp = await toffee.sessions.cancel(CancelSessionRequest(id="sess_123"))    # CancelSessionResponse
```

### Payments

```python
from toffeepay import (
    GetPaymentRequest, ListPaymentsRequest,
    CompletePaymentRequest, CancelPaymentRequest,
)

resp = await toffee.payments.get(GetPaymentRequest(id="pay_123"))             # GetPaymentResponse
resp = await toffee.payments.list(ListPaymentsRequest(game_id="game_1"))      # ListPaymentsResponse
resp = await toffee.payments.complete(CompletePaymentRequest(id="pay_123"))   # CompletePaymentResponse
resp = await toffee.payments.cancel(CancelPaymentRequest(id="pay_123"))       # CancelPaymentResponse
```

### Refunds

```python
from toffeepay import CreateRefundRequest, GetRefundRequest, ListRefundsRequest

resp = await toffee.refunds.create(CreateRefundRequest(payment_id="pay_123")) # CreateRefundResponse
resp = await toffee.refunds.get(GetRefundRequest(id="ref_123"))               # GetRefundResponse
resp = await toffee.refunds.list(ListRefundsRequest(payment_id="pay_123"))    # ListRefundsResponse
```

### Accounts

```python
from toffeepay import GetAccountRequest, ListAccountsRequest

resp = await toffee.accounts.get(GetAccountRequest(id="acc_123"))             # GetAccountResponse
resp = await toffee.accounts.list(ListAccountsRequest(game_id="game_1"))      # ListAccountsResponse
```

### Deposits

```python
from toffeepay import GetDepositRequest, ListDepositsRequest

resp = await toffee.deposits.get(GetDepositRequest(id="dep_123"))             # GetDepositResponse
resp = await toffee.deposits.list(ListDepositsRequest(game_id="game_1"))      # ListDepositsResponse
```

## Code Generation

Proto stubs are generated into `toffeepay/_gen/`. To regenerate:

```bash
buf generate
```

Requires [buf CLI](https://buf.build/docs/installation). Source protos: [buf.build/toffeepay/toffee](https://buf.build/toffeepay/toffee).

## License

[MIT](LICENSE)
