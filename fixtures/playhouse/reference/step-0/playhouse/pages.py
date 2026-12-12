"""Subscriber and office pages: what is shown at each address."""

from http.server import BaseHTTPRequestHandler


class Pages(BaseHTTPRequestHandler):
    """Answers each request for a page."""

    def do_GET(self):
        self.send_error(404)
