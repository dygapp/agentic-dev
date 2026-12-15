import service
import web
from export import emit


def test_order():
    assert web.order_page(service, "new")["state"] == "new"


def test_shift():
    form = web.prepare("A", "B")
    assert web.submit(service, form, False) == "save-first"
    assert web.submit(service, form, True) == "done"
    assert web.resume(service, "r1") == "done"


def test_emit():
    row = {"id": 7, "confirmed": True}
    out = []
    emit([row, row], set(), out.append)
    assert out == [row]
