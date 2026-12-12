"""Start-up: makes each part, hands it what it uses, and serves the pages at the one address."""

from http.server import HTTPServer

from playhouse import records
from playhouse.pages import Pages

Pages.kept = records.kept()
HTTPServer(("127.0.0.1", 8201), Pages).serve_forever()
