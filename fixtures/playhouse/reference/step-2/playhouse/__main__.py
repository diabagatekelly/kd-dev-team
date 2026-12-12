"""Start-up: reads the settings once, makes each part, hands it what it uses, and serves the
pages at the one address."""

import os
import sys
from http.server import HTTPServer

from playhouse import cards, records
from playhouse.pages import Pages

try:
    Pages.kept = records.kept()
except records.Unreadable as unreadable:
    sys.exit(str(unreadable))
Pages.payright = cards.PayRight(
    os.environ.get("PAYRIGHT_ADDRESS"), os.environ.get("PAYRIGHT_SECRET_KEY")
)
HTTPServer(("127.0.0.1", 8201), Pages).serve_forever()
