import httpx
import respx

from caia_discord_alert import send


@respx.mock
def test_send_success():
    route = respx.post("https://discord.com/api/webhooks/1/abc").mock(return_value=httpx.Response(204))
    assert send("hello", webhook="https://discord.com/api/webhooks/1/abc") is True
    assert route.called


@respx.mock
def test_send_no_webhook_returns_false():
    assert send("hello", webhook="") is False


@respx.mock
def test_send_truncates_long_message():
    route = respx.post("https://d.example/hook").mock(return_value=httpx.Response(204))
    long = "x" * 5000
    send(long, webhook="https://d.example/hook")
    assert len(route.calls[0].request.content) < 5000


@respx.mock
def test_send_5xx_returns_false():
    respx.post("https://d.example/hook").mock(return_value=httpx.Response(503))
    assert send("hello", webhook="https://d.example/hook") is False


@respx.mock
def test_send_network_error_returns_false():
    respx.post("https://d.example/hook").mock(side_effect=httpx.ConnectError("boom"))
    assert send("hello", webhook="https://d.example/hook") is False


@respx.mock
def test_extras_merged():
    route = respx.post("https://d.example/hook").mock(return_value=httpx.Response(204))
    send("hi", webhook="https://d.example/hook", extras={"username": "bot"})
    body = route.calls[0].request.content.decode()
    assert "username" in body and "bot" in body
