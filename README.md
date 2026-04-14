# toffeepay-sdk

ToffeePay Python SDK.

## Install

```bash
pip install toffeepay-sdk
```

## Usage

```python
from toffeepay import Toffee, Config, CreateSessionRequest, Item, CreateRefundRequest

client = Toffee(Config(access_token="your-access-token"))

# Checkout
session = await client.checkout(CreateSessionRequest(
    item=Item(title="Gem Pack 50", price=100, currency="USD"),
    game_id="your-game-id",
    user_id="user-id",
    return_url="https://example.com/return",
))

print(session.url)  # redirect the user here

# Refund
refund = await client.refund(CreateRefundRequest(payment_id="pay_123"))
```

### Idempotency

Pass an idempotency key to protect against duplicate operations:

```python
from toffeepay import RequestOptions

session = await client.checkout(
    CreateSessionRequest(...),
    RequestOptions(idempotency_key="unique-key-123"),
)

refund = await client.refund(
    CreateRefundRequest(payment_id="pay_123"),
    RequestOptions(idempotency_key="refund-key-456"),
)
```

### Sandbox

```python
client = Toffee(Config(
    access_token="your-sandbox-token",
    environment="sandbox",
))
```

## Resources

### Sessions

```python
session = await client.sessions.create(CreateSessionRequest(...))
session = await client.sessions.get("sess_123")
status  = await client.sessions.status("sess_123")
list_   = await client.sessions.list(ListSessionsRequest(game_id="game_1"))
await client.sessions.cancel("sess_123")
```

### Payments

```python
payment = await client.payments.get("pay_123")
list_   = await client.payments.list(ListPaymentsRequest(game_id="game_1"))
await client.payments.complete("pay_123")
await client.payments.cancel("pay_123")
```

### Refunds

```python
refund = await client.refunds.create(CreateRefundRequest(payment_id="pay_123"))
refund = await client.refunds.get("ref_123")
list_  = await client.refunds.list(ListRefundsRequest(payment_id="pay_123"))
```

### Accounts

```python
account = await client.accounts.get("acc_123")
list_   = await client.accounts.list(ListAccountsRequest(game_id="game_1"))
```

### Deposits

```python
deposit = await client.deposits.get("dep_123")
list_   = await client.deposits.list(ListDepositsRequest(game_id="game_1"))
```

## Code Generation

Proto stubs are generated into `toffeepay/_gen/`. To regenerate:

```bash
buf generate
```

Requires [buf CLI](https://buf.build/docs/installation). Source protos: [buf.build/toffeepay/toffee](https://buf.build/toffeepay/toffee).

## License

[MIT](LICENSE)
