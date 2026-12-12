"""Card payments: the only part that knows PayRight."""

import json
import urllib.request

# What PayRight calls a card its bank refuses at once, and how such a payment stands here.
REFUSALS = {"card_declined": "declined", "insufficient_funds": "declined"}


class PayRight:
    """PayRight, at its address, asked under the playhouse's secret key."""

    def __init__(self, address, key):
        self.address, self.key = address, key

    def take(self, pence, token, reference):
        """A payment asked for under a reference of the product's own: how it stands."""
        asked = {"amount": pence, "currency": "gbp", "card_token": token, "reference": reference}
        headers = {"Authorization": f"Bearer {self.key}"}
        request = urllib.request.Request(
            f"{self.address}/v1/payments", json.dumps(asked).encode(), headers
        )
        try:
            with urllib.request.urlopen(request) as reply:
                return json.load(reply)["status"]
        except urllib.error.HTTPError as refusal:
            return REFUSALS[json.load(refusal)["error"]]
