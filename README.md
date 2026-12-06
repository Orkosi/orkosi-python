# Orkosi Python library

The official Python library for the [Orkosi](https://orkosi.com) API. Create products, run tasks, publish to social
networks, manage ads and read analytics from your own code or from an agent you run.

- No dependencies: the standard library only. Python 3.9 or later.
- Type hints included.
- Every route of the public API is a method: see the [method reference](API.md).

## Install

```bash
pip install git+https://github.com/Orkosi/orkosi-python.git
```

## First call

Get an API key ([how](https://orkosi.com/docs/ai-agents)) and keep it in the `ORKOSI_API_KEY` environment variable.

```python
from orkosi import Orkosi

orkosi = Orkosi()  # reads ORKOSI_API_KEY

me = orkosi.account.me()["data"]
print(me)

products = orkosi.products.list_products({"limit": 10})["data"]

task = orkosi.tasks.create_task(
    {
        "product_id": products[0]["id"],
        "title": "Add a pricing page with three plans",
    }
)["data"]
print(task["id"], task["status"])
```

The key can be given in code instead:

```python
import os

from orkosi import Orkosi

orkosi = Orkosi(api_key=os.environ["ORKOSI_API_KEY"])
```

## How a method is shaped

One attribute per area of the API (`account`, `products`, `tasks`, `social`, `ads`, `billing`, `bookings`, `radar`,
`tools` and more), one method per route. The arguments are always in the same order:

1. the values of the route, in order (`get_product(id)`, `update_ad_set(id, set_id, body)`);
2. `body`, a dict with the JSON to send, when the route takes one;
3. `query`, a dict with the query parameters, when the route has any.

The query parameters are always one dict, so a name such as `from` is never in the way. Every method returns the
parsed JSON answer, as the API sent it: a dict with `data` and `meta` for a list, with `data` for one item.

```python
orkosi.social.create_social_post(
    {"content": "We are live", "platforms": ["linkedin"]}
)
orkosi.products.get_product_analytics(42, {"period": "30d"})
orkosi.social.list_social_posts({"from": "2026-01-01", "status": "published"})
```

A route this version does not name yet is one call away:

```python
orkosi.request("GET", "/products", {"limit": 1})
orkosi.request("POST", "/tasks", body={"product_id": 42, "title": "Fix the footer"})
```

## Errors

A status outside 2xx raises an `OrkosiError`:

```python
from orkosi import Orkosi, OrkosiError

orkosi = Orkosi()

try:
    orkosi.products.get_product(999)
except OrkosiError as err:
    err.status  # 404
    err.code  # "NOT_FOUND", the stable code of the API
    err.message  # "GET /products/999: 404 Product not found"
    err.request_id  # quote it when you ask for support
    err.body  # the answer as the API sent it
```

When no answer arrives (network, timeout) the error is an `OrkosiConnectionError`, a kind of `OrkosiError` with
status 0.

## Configuration

```python
orkosi = Orkosi(
    api_key="ak_...",  # default: ORKOSI_API_KEY
    base_url="https://orkosi.com",  # default: ORKOSI_API_URL, then https://orkosi.com
    timeout=60,  # seconds one attempt may wait for the server
    max_retries=2,  # see below
    transport=None,  # bring your own HTTP client, see below
)
```

Retries: a rate limit (429) is waited out and repeated for any call, following the `Retry-After` header. An
unreachable gateway (502, 503, 504) or a network failure is repeated for a read (GET) only, so a write is never
sent twice.

Transport: the library sends its calls with `urllib` from the standard library. To use another HTTP client, pass a
function `transport(method, url, headers, body, timeout)` that returns `(status, headers, body_bytes)` for any
status and raises when no answer arrives.

## Other ways to use Orkosi

- From an AI assistant: the [MCP server](https://orkosi.com/build-with) at `https://orkosi.com/api/v1/public/mcp`.
- The API document: [OpenAPI 3.1](https://orkosi.com/api/v1/public/openapi.json).
- Documentation: [orkosi.com/docs](https://orkosi.com/docs).

## Support

Questions and problems: [orkosi.com/support](https://orkosi.com/support). Service state:
[status.orkosi.com](https://status.orkosi.com).

## License

[MIT](LICENSE)
