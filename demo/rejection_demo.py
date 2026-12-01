"""Reference demo: a small rejection follow up helper.

Every sample identifier, reason, and value in this file is invented.
The demo models one idea behind leanx: rejection follow up is run as a
guided worklist, where each rejected item is routed by its reason and
ends in a clear state, corrected, waiting, or escalated for a person
to look at. Records stay in the pharmacy approved system of record.
This demo only tracks invented item identifiers in memory.
It is not the leanx product and it calls no network.
"""

MAX_ATTEMPTS = 3


class RejectionQueue:
    def __init__(self):
        self.items = []
        self.results = {}
        self.rejected = []

    def add_items(self, items):
        for item in items:
            item_id = item.get("id", "")
            if not item_id or not str(item_id).strip():
                self.rejected.append("missing identifier")
                continue
            if item_id in self.results or any(
                existing["id"] == item_id for existing in self.items
            ):
                self.rejected.append("duplicate item")
                continue
            self.items.append(item)

    def route_all(self):
        for item in self.items:
            item_id = item["id"]
            reason = item.get("reason")
            attempts = item.get("attempts", 0)
            info_received = item.get("info_received")
            if attempts >= MAX_ATTEMPTS:
                outcome = "escalated"
            elif reason is None:
                outcome = "waiting"
            elif reason == "data_entry":
                outcome = "corrected"
            elif info_received is None or info_received is False:
                outcome = "waiting"
            else:
                outcome = "corrected"
            self.results[item_id] = outcome
        return self.results

    def count(self, outcome):
        return sum(1 for value in self.results.values() if value == outcome)


SAMPLE_ITEMS = [
    {"id": "R001", "reason": "data_entry", "attempts": 1, "info_received": None},
    {"id": "R002", "reason": "missing_info", "attempts": 1, "info_received": True},
    {"id": "R003", "reason": "missing_info", "attempts": 1, "info_received": False},
    {"id": "R004", "reason": None, "attempts": 1, "info_received": None},
    {"id": "R005", "reason": "data_entry", "attempts": 3, "info_received": None},
    {"id": "R006", "reason": "prior_auth_required", "attempts": 1, "info_received": False},
    {"id": "R007", "reason": "prior_auth_required", "attempts": 2, "info_received": True},
    {"id": "R002", "reason": "missing_info", "attempts": 1, "info_received": True},
    {"id": "", "reason": "data_entry", "attempts": 1, "info_received": None},
]


def main():
    received = len(SAMPLE_ITEMS)
    queue = RejectionQueue()
    queue.add_items(SAMPLE_ITEMS)
    accepted = len(queue.items)
    results = queue.route_all()

    reasons = []
    for reason in queue.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Items received: %d" % received)
    print("Items accepted: %d" % accepted)
    print("Corrected: %d" % queue.count("corrected"))
    print("Waiting: %d" % queue.count("waiting"))
    print("Escalated: %d" % queue.count("escalated"))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for item_id in sorted(results):
        print("%s: %s" % (item_id, results[item_id]))

    assert received == 9
    assert accepted == 7
    assert queue.count("corrected") == 3
    assert queue.count("waiting") == 3
    assert queue.count("escalated") == 1
    assert results["R001"] == "corrected"
    assert results["R002"] == "corrected"
    assert results["R003"] == "waiting"
    assert results["R004"] == "waiting"
    assert results["R005"] == "escalated"
    assert results["R006"] == "waiting"
    assert results["R007"] == "corrected"
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
