def menu(staff):
    return ["/orders", "/shift-desk"] if staff else ["/orders"]


def order_page(api, state):
    return api.orders(state=state)


def prepare(person, slot):
    return {"person": person, "slot": slot.encode("utf-8").hex()}


def submit(api, form, saved):
    if not saved:
        return "save-first"
    return display(api.shift(form))


def resume(api, receipt):
    return display(api.lookup({"ref": receipt}))


def display(reply):
    status, data = reply
    if status == 409 and data.get("final") is True:
        return "closed"
    if status == 409:
        return "refresh"
    return "done" if status == 200 else "lookup"
