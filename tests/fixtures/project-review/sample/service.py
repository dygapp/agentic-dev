def orders(state=None, start=None, venue=None):
    return {"state": state, "start": start, "venue": venue}


def shift(form, stale=False, denied=False):
    bytes.fromhex(form["slot"]).decode("utf-8")
    if stale:
        return 409, {"code": "STALE"}
    if denied:
        return 409, {"final": True, "result": "DENIED"}
    return 200, {"person": form["person"]}


def lookup(body):
    return 200, {"receipt": body["ref"]}
