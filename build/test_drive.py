#!/usr/bin/env python3
"""The helper that drives pages does what is asked and refuses what it should. No model, no cost.

    python3 -I -m unittest -q

The helper is the build's own, `helper/` beside this file: the start lays it into a project's tests where the plan's stack serves pages a
browser that runs no script can read (`start.py`), and the playhouse's starting places lay the same copy (`fixtures/playhouse/starting_place.py`).

Every page here is made up and served by a small real server on 127.0.0.1
that these tests start themselves; two of them, so that a redirect and a
cookie can be seen crossing, or not crossing, from one address to another.
"""
import http.server
import importlib.util
import pathlib
import socket
import socketserver
import threading
import time
import unittest
import urllib.parse


def _load(path):
    spec = importlib.util.spec_from_file_location("drive", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


drive = _load(pathlib.Path(__file__).resolve().parent / "helper" / "drive.py")

DROP = object()     # a reply that closes the connection without a byte


class _Server(socketserver.ThreadingMixIn, socketserver.TCPServer):
    """Python's own HTTPServer asks the machine for its full name when it binds, which can take 20 seconds."""
    daemon_threads = True
    allow_reuse_address = True

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name = "127.0.0.1"
        self.server_port = self.server_address[1]


class _Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *said):
        pass

    def _answer(self):
        site = self.server.site
        length = int(self.headers.get("Content-Length") or 0)
        asked = {"method": self.command, "path": self.path,
                 "headers": {name.lower(): value for name, value in self.headers.items()},
                 "body": self.rfile.read(length).decode("utf-8") if length else ""}
        site.asked.append(asked)
        reply = site.pages.get(self.path.split("?")[0], (404, [], "<h1>Not found</h1>"))
        if callable(reply):
            reply = reply(asked)
        if reply is DROP:
            self.connection.shutdown(socket.SHUT_RDWR)
            return
        status, headers, body = (200, [], reply) if isinstance(reply, str) else reply
        raw = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        if not any(name.lower() == "content-type" for name, _ in headers):
            self.send_header("Content-Type", "text/html; charset=utf-8")
        for name, value in headers:
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    do_GET = do_POST = _answer


class Site:
    """A made-up site: `pages` says what each path answers, `asked` holds every request received."""

    def __init__(self):
        self.pages, self.asked = {}, []
        self.server = _Server(("127.0.0.1", 0), _Handler)
        self.server.site = self
        self.at = "http://127.0.0.1:%d" % self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def got(self, method=None):
        """The requests received, as (method, path) pairs, or the paths of one method."""
        if method is None:
            return [(a["method"], a["path"]) for a in self.asked]
        return [a["path"] for a in self.asked if a["method"] == method]


def to(address, status=302):
    return (status, [("Location", address)], "")


def sent(asked):
    """What a form sent: the pairs of the body of a POST, or of the query of a GET, in order."""
    text = asked["body"] if asked["method"] == "POST" else urllib.parse.urlsplit(asked["path"]).query
    return urllib.parse.parse_qsl(text, keep_blank_values=True)


class Case(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site, cls.other = Site(), Site()
        cls.addClassCleanup(cls.site.close)
        cls.addClassCleanup(cls.other.close)

    def setUp(self):
        for site in (self.site, self.other):
            site.pages.clear()
            del site.asked[:]

    def at(self, body, path="/"):
        """A person who has opened a page of the site with this body."""
        self.site.pages[path] = "<html><head><title>A title</title></head><body>%s</body></html>" % body
        person = drive.person()
        person.open(self.site.at + path)
        return person

    def refused(self, saying=None):
        """What follows must be refused; `saying` must be in the message."""
        return self.assertRaisesRegex(drive.Refused, saying or "")


class Opening(Case):
    def test_a_page_is_opened_and_read(self):
        self.site.pages["/page"] = "<h1>Hello</h1>"
        person = drive.person()
        self.assertIsNone(person.open(self.site.at + "/page?a=1"))
        self.assertEqual(person.status(), 200)
        self.assertEqual(person.source(), "<h1>Hello</h1>")
        self.assertEqual(person.text(), "Hello")
        self.assertEqual(person.address(), self.site.at + "/page?a=1")
        self.assertEqual(person.addresses(), [self.site.at + "/page?a=1"])
        self.assertEqual(self.site.got(), [("GET", "/page?a=1")])

    def test_a_page_sent_with_an_error_status_is_a_page(self):
        self.site.pages["/gone"] = (404, [], "<h1>Not found</h1><a href='/'>Home</a>")
        self.site.pages["/broken"] = (500, [], "<p>Something broke</p>")
        self.site.pages["/"] = "<p>Home page</p>"
        person = drive.person()
        person.open(self.site.at + "/broken")
        self.assertEqual((person.status(), person.text()), (500, "Something broke"))
        person.open(self.site.at + "/gone")
        self.assertEqual((person.status(), person.text()), (404, "Not found Home"))
        person.follow("Home")                    # a page with an error status can be acted on like any other
        self.assertEqual((person.status(), person.text()), (200, "Home page"))

    def test_redirects_are_followed_and_every_address_asked_for_is_kept_in_order(self):
        self.site.pages["/one"] = to("/two?x=1")                      # a path alone
        self.site.pages["/two"] = to(self.site.at + "/three", 301)    # a whole address
        self.site.pages["/three"] = to("four", 307)                   # beside the page
        self.site.pages["/four"] = to("/five", 308)
        self.site.pages["/five"] = to("/end#part", 303)
        self.site.pages["/end"] = "<p>The end</p>"
        person = drive.person()
        person.open(self.site.at + "/one")
        paths = ["/one", "/two?x=1", "/three", "/four", "/five", "/end"]
        self.assertEqual(person.addresses(), [self.site.at + path for path in paths])
        self.assertEqual(self.site.got(), [("GET", path) for path in paths])
        self.assertEqual(person.address(), self.site.at + "/end")
        self.assertEqual((person.status(), person.text()), (200, "The end"))
        person.open(self.site.at + "/end")
        self.assertEqual(len(person.addresses()), 7, "the addresses are of the person's whole life, not of the last page")

    def test_a_redirect_is_followed_from_one_site_to_another_and_back(self):
        self.site.pages["/out"] = to(self.other.at + "/form?return_to=" + urllib.parse.quote(self.site.at + "/back", safe=""))
        self.other.pages["/form"] = to(self.site.at + "/back?token=t1")
        self.site.pages["/back"] = "<p>Back</p>"
        person = drive.person()
        person.open(self.site.at + "/out")
        self.assertEqual(person.address(), self.site.at + "/back?token=t1")
        self.assertEqual(person.addresses()[1], self.other.at + "/form?return_to=" + urllib.parse.quote(self.site.at + "/back", safe=""))
        self.assertEqual(self.other.got(), [("GET", "/form?return_to=" + urllib.parse.quote(self.site.at + "/back", safe=""))])
        self.assertEqual(person.text(), "Back")

    def test_the_headers_of_the_page_now_shown_are_read_by_name_in_small_letters(self):
        self.site.pages["/first"] = (302, [("Location", "/kept"), ("Cache-Control", "max-age=60")], "")
        self.site.pages["/kept"] = (200, [("Cache-Control", "no-store"), ("X-Frame-Options", "DENY"), ("Vary", "Cookie"), ("Vary", "Origin")], "<p>Hers alone</p>")
        person = drive.person()
        with self.refused("no page open"):
            person.headers()
        person.open(self.site.at + "/first")
        said = person.headers()
        self.assertEqual((said["cache-control"], said["x-frame-options"], said["vary"]), ("no-store", "DENY", "Cookie, Origin"), "the last reply's, after the redirect")
        self.assertEqual(said["content-type"], "text/html; charset=utf-8")
        said.clear()
        self.assertEqual(person.headers()["cache-control"], "no-store", "what is handed out is a copy")

    def test_the_helper_passes_for_its_length_where_a_file_is_300_lines_at_most(self):
        for name in ("drive.py", "drive_page.py", "drive_wire.py"):
            lines = (drive.pathlib.Path(drive.__file__).with_name(name)).read_text(encoding="utf-8").splitlines()
            self.assertLessEqual(len(lines), 300, name)
            self.assertLessEqual(max(len(line) for line in lines), 100, name)

    def test_a_redirect_status_with_nowhere_to_go_is_a_page(self):
        self.site.pages["/odd"] = (302, [], "<p>Nowhere</p>")
        person = drive.person()
        person.open(self.site.at + "/odd")
        self.assertEqual((person.status(), person.text()), (302, "Nowhere"))

    def test_redirects_without_end_are_refused(self):
        self.site.pages["/a"] = to("/b")
        self.site.pages["/b"] = to("/a")
        with self.refused("redirects"):
            drive.person().open(self.site.at + "/a")
        self.assertLessEqual(len(self.site.asked), drive.MOST_REDIRECTS + 1)

    def test_an_address_that_is_not_whole_is_refused(self):
        for address in ("/page", "page", "127.0.0.1/page", "ftp://127.0.0.1/page", ""):
            with self.subTest(address=address), self.refused("whole address"):
                drive.person().open(address)

    def test_nothing_can_be_done_or_read_before_a_page_is_open(self):
        person = drive.person()
        self.assertEqual(person.addresses(), [])
        for act in (person.text, person.source, person.status, person.address, lambda: person.follow("Home"),
                    lambda: person.fill("Name", "x"), lambda: person.press("Go")):
            with self.refused("no page open yet"):
                act()

    def test_nothing_answering_is_said_as_no_answer_and_names_the_address(self):
        with socket.socket() as taken:
            taken.bind(("127.0.0.1", 0))
            nowhere = "http://127.0.0.1:%d/page" % taken.getsockname()[1]
        person = drive.person()                  # the port was free a moment ago and nothing listens on it now
        with self.assertRaisesRegex(drive.NoAnswer, "/page"):
            person.open(nowhere)
        self.assertEqual(person.addresses(), [nowhere], "the address was asked for all the same")

    def test_a_connection_closed_without_a_byte_is_no_answer_and_the_page_before_stays(self):
        self.site.pages["/dropped"] = DROP
        person = self.at("<p>Before</p><a href='/dropped'>On</a>")
        with self.assertRaises(drive.NoAnswer):
            person.follow("On")
        self.assertEqual(person.text(), "Before On")
        self.assertEqual(person.address(), self.site.at + "/")

    def test_a_slow_page_is_waited_for(self):
        def slow(asked):
            time.sleep(0.4)
            return "<p>At last</p>"
        self.site.pages["/slow"] = slow
        person = drive.person()
        person.open(self.site.at + "/slow")
        self.assertEqual(person.text(), "At last")
        self.assertGreaterEqual(drive.WAIT, 30, "the product may wait 10 seconds for its provider before it answers")

    def test_the_source_is_decoded_as_the_reply_says(self):
        self.site.pages["/latin"] = (200, [("Content-Type", "text/html; charset=iso-8859-1")], "<p>Zoë £5</p>".encode("latin-1"))
        self.site.pages["/plain"] = (200, [("Content-Type", "text/html")], "<p>Zoë £5</p>".encode("utf-8"))
        person = drive.person()
        for path in ("/latin", "/plain"):
            person.open(self.site.at + path)
            self.assertEqual(person.source(), "<p>Zoë £5</p>")
            self.assertEqual(person.text(), "Zoë £5")

    def test_no_script_is_run(self):
        person = self.at("<p id='p'>As sent</p><script>document.getElementById('p').textContent = 'Changed';"
                         "location.href = '/elsewhere';</script><noscript><p>No script here</p></noscript>")
        self.assertEqual(person.text(), "As sent No script here")
        self.assertEqual(self.site.got(), [("GET", "/")])


class Reading(Case):
    def test_the_text_is_the_words_a_person_reads(self):
        person = self.at("""
            <style>p { color: red }</style>
            <h1>Your   renewal</h1>
            <p>Your renewal is recorded.</p><p>Your payment of &pound;212.50 is <b>being</b> tak<span>en</span>.</p>
            <ul><li>one</li><li>two</li></ul>line<br>break
            <form method="post"><button>Look
               again</button><input type="submit" value="Send &amp; go"><input type="hidden" name="h" value="secret">
               <input type="text" name="t" value="typed"></form>
            <a href="/x">See your season ticket</a>
            <!-- a note -->
            <p hidden>Not shown <span>at all</span></p><div hidden><div>Nor</div> this</div>
            <template><p>Nor a template</p></template>
            <script>var words = "<p>not words</p>";</script>
            <p>Zo&euml; &#163;5 &lt;b&gt;</p>""")
        self.assertEqual(person.text(),
                         "Your renewal Your renewal is recorded. Your payment of £212.50 is being taken. one two line break "
                         "Look again Send & go See your season ticket Zoë £5 <b>")

    def test_the_source_is_the_page_as_sent(self):
        body = "<p>Zo&euml;  &pound;5</p>\n<script>1</script>"
        person = self.at(body)
        self.assertEqual(person.source(), "<html><head><title>A title</title></head><body>%s</body></html>" % body)


class Following(Case):
    def test_the_link_with_exactly_those_words_is_followed(self):
        self.site.pages["/a"] = "<p>Page A</p>"
        self.site.pages["/b"] = "<p>Page B</p>"
        person = self.at("<a href='/a'>Renew it</a> <a href='/b'>\n  Renew <em>it</em>   now </a> <a href='/a'>Renew it now please</a>")
        self.assertIsNone(person.follow("Renew it now"))
        self.assertEqual(person.text(), "Page B")
        self.assertEqual(person.addresses(), [self.site.at + "/", self.site.at + "/b"])

    def test_a_link_is_followed_from_the_address_the_page_was_reached_at(self):
        self.site.pages["/start"] = to("/deep/er/page")
        self.site.pages["/deep/er/page"] = "<a href='next?n=1#top'>Next</a> <a href='../up'>Up</a> <a href='?q=2'>Same</a>"
        self.site.pages["/deep/er/next"] = "<p>Next page</p>"
        self.site.pages["/deep/up"] = "<p>Up page</p>"
        for words, address in (("Next", "/deep/er/next?n=1"), ("Up", "/deep/up"), ("Same", "/deep/er/page?q=2")):
            person = drive.person()
            person.open(self.site.at + "/start")
            person.follow(words)
            self.assertEqual(person.address(), self.site.at + address)

    def test_a_link_to_another_site_and_a_base_address_are_honoured(self):
        self.other.pages["/there"] = "<p>There</p>"
        self.other.pages["/based/x"] = "<p>Based</p>"
        person = self.at("<a href='%s/there'>Away</a>" % self.other.at)
        person.follow("Away")
        self.assertEqual((person.address(), person.text()), (self.other.at + "/there", "There"))
        self.site.pages["/b"] = "<html><head><base href='%s/based/'></head><body><a href='x'>Go</a></body></html>" % self.other.at
        person.open(self.site.at + "/b")
        person.follow("Go")
        self.assertEqual((person.address(), person.text()), (self.other.at + "/based/x", "Based"))

    def test_no_such_link_is_refused_and_nothing_is_asked_for(self):
        person = self.at("<a href='/a'>Back to renewals</a> <a>Home</a> <button>Press me</button> <p>Plain words</p>"
                         "<a href='/h' hidden>Hidden</a> <p hidden><a href='/h'>Inside hidden</a></p>")
        for words in ("Back", "Back to renewals now", "back to renewals", "Back to renewals.", "Home", "Press me",
                      "Plain words", "Hidden", "Inside hidden", "", "/a"):
            with self.subTest(words=words), self.refused("no link"):
                person.follow(words)
        self.assertEqual(self.site.got(), [("GET", "/")])
        self.assertEqual(person.address(), self.site.at + "/")

    def test_the_refusal_says_what_links_the_page_has(self):
        person = self.at("<a href='/a'>Back to renewals</a>")
        with self.refused(r"no link read exactly 'Back'.*\['Back to renewals'\]"):
            person.follow("Back")

    def test_two_such_links_are_refused_even_to_one_address(self):
        person = self.at("<a href='/a'>Back</a> <p><a href='/a'> Back </a></p>")
        with self.refused("2 links"):
            person.follow("Back")
        self.assertEqual(self.site.got(), [("GET", "/")])


FORM = """
<form method="post" action="/send?kept=1">
  <label for="card">Card number</label> <input id="card" name="number">
  <label>Name on   card <input name="holder" value="as sent"></label>
  <label for="note">A note</label> <textarea id="note" name="note">
first line</textarea>
  <input type="hidden" name="return_to" value="http://x.example/back?a=1&amp;b=2">
  <input type="checkbox" name="ticked" checked> <input type="checkbox" name="unticked" value="u">
  <input type="radio" name="size" value="small"> <input type="radio" name="size" value="large" checked>
  <select name="colour"><option value="r">Red</option><option selected>Green</option></select>
  <select name="first"><option>One</option><option>Two</option></select>
  <input name="off" value="x" disabled> <input value="nameless"> <input type="file" name="upload">
  <button name="which" value="this">Use this card</button>
  <input type="submit" name="other" value="Another way">
</form>
<form action="/elsewhere"><label>Other form <input name="elsewhere"></label><button>Search</button></form>
"""


class FillingAndPressing(Case):
    def setUp(self):
        super().setUp()
        self.site.pages["/send"] = "<p>Sent</p>"
        self.site.pages["/elsewhere"] = "<p>Elsewhere</p>"

    def test_a_form_sent_says_which_site_its_page_came_from_and_a_page_asked_for_does_not(self):
        person = self.at(FORM)
        self.assertNotIn("origin", self.site.asked[-1]["headers"])
        person.press("Use this card")
        self.assertEqual(self.site.asked[-1]["headers"]["origin"], self.site.at)

    def test_what_is_typed_is_sent_with_the_rest_of_the_form_as_the_page_says(self):
        person = self.at(FORM)
        self.assertIsNone(person.fill("Card number", "4000 0000 0000 0010"))
        person.fill("Name on card", "Zoë Brandão & co = £5")
        person.fill("Other form", "not of this form")
        self.assertEqual(len(self.site.asked), 1, "typing sends nothing")
        self.assertIsNone(person.press("Use this card"))
        asked = self.site.asked[-1]
        self.assertEqual((asked["method"], asked["path"]), ("POST", "/send?kept=1"))
        self.assertEqual(asked["headers"]["content-type"], "application/x-www-form-urlencoded")
        self.assertEqual(sent(asked), [
            ("number", "4000 0000 0000 0010"), ("holder", "Zoë Brandão & co = £5"), ("note", "first line"),
            ("return_to", "http://x.example/back?a=1&b=2"), ("ticked", "on"), ("size", "large"), ("colour", "Green"),
            ("first", "One"), ("which", "this")])
        self.assertEqual((person.text(), person.address()), ("Sent", self.site.at + "/send?kept=1"))

    def test_a_field_not_typed_in_is_sent_as_the_page_holds_it_and_each_button_sends_its_own_name(self):
        person = self.at(FORM)
        person.fill("A note", "two\nlines")
        person.press("Another way")
        pairs = sent(self.site.asked[-1])
        self.assertEqual(pairs[:3], [("number", ""), ("holder", "as sent"), ("note", "two\nlines")])
        self.assertEqual(pairs[-1], ("other", "Another way"))
        self.assertNotIn("which", dict(pairs))

    def test_typing_twice_keeps_the_last_and_a_new_page_forgets_what_was_typed(self):
        person = self.at(FORM)
        person.fill("Card number", "1")
        person.fill("Card number", 2)
        person.press("Use this card")
        self.assertEqual(sent(self.site.asked[-1])[0], ("number", "2"))
        person.open(self.site.at + "/")
        person.fill("Card number", "3")
        person.open(self.site.at + "/")
        person.press("Use this card")
        self.assertEqual(sent(self.site.asked[-1])[0], ("number", ""))

    def test_a_form_sent_by_get_puts_what_it_holds_in_the_address(self):
        self.site.pages["/find"] = "<p>Found</p>"
        person = self.at("<form action='/find?old=1#part'><label>Words <input name='q'></label>"
                         "<input type='hidden' name='return_to' value='http://x.example/b?a=1'><input type='submit' value='Use this card'></form>")
        person.fill("Words", "a b&c")
        person.press("Use this card")
        address = self.site.at + "/find?q=a+b%26c&return_to=http%3A%2F%2Fx.example%2Fb%3Fa%3D1"
        self.assertEqual(person.address(), address)
        self.assertEqual(person.addresses()[-1], address)
        self.assertEqual(self.site.got()[-1], ("GET", address[len(self.site.at):]))
        self.assertEqual(person.text(), "Found")

    def test_a_form_with_no_action_is_sent_to_the_page_it_is_on(self):
        # A base address is for the links and actions a page names; a form that names none goes to its own page.
        person = self.at("<base href='%s/'><form method='post'><button>Look again</button></form>" % self.other.at, "/here")
        self.site.pages["/here"] = lambda asked: "<p>Looked by %s</p>" % asked["method"]
        person.press("Look again")
        self.assertEqual(self.site.got()[-1], ("POST", "/here"))
        self.assertEqual(person.text(), "Looked by POST")
        self.assertEqual(self.other.asked, [])

    def test_pressing_does_not_load_the_page_again_first(self):
        tokens = iter("abc")
        self.site.pages["/t"] = lambda asked: ("<form method='post' action='/send'><input type='hidden' name='token' "
                                               "value='%s'><button>Go</button></form>" % next(tokens))
        person = drive.person()
        person.open(self.site.at + "/t")
        person.press("Go")
        self.assertEqual(self.site.got(), [("GET", "/t"), ("POST", "/send")])
        self.assertEqual(sent(self.site.asked[-1]), [("token", "a")])

    def test_what_follows_a_form_sent_by_post_is_asked_for_as_a_browser_does(self):
        self.site.pages["/after"] = lambda asked: "<p>After by %s with %r</p>" % (asked["method"], asked["body"])
        form = "<form method='post' action='/send'><input type='hidden' name='a' value='1'><button>Go</button></form>"
        for status, method, body in ((303, "GET", ""), (302, "GET", ""), (301, "GET", ""), (307, "POST", "a=1"), (308, "POST", "a=1")):
            with self.subTest(status=status):
                self.site.pages["/send"] = to("/after", status)
                person = self.at(form)
                person.press("Go")
                self.assertEqual(person.text(), "After by %s with %r" % (method, body))
                self.assertEqual(person.addresses()[-2:], [self.site.at + "/send", self.site.at + "/after"])
                self.assertEqual(person.status(), 200)

    def test_a_button_may_name_its_form_and_its_own_address_and_way(self):
        self.site.pages["/own"] = "<p>Own</p>"
        person = self.at("<form id='f' action='/send' method='post'><input type='hidden' name='a' value='1'></form>"
                         "<button form='f'>Far</button> <input form='f' type='hidden' name='b' value='2'>"
                         "<form action='/send'><input type='hidden' name='c' value='3'>"
                         "<button formaction='/own' formmethod='post'>Own way</button></form>")
        person.press("Far")
        self.assertEqual(self.site.got()[-1], ("POST", "/send"))
        self.assertEqual(sent(self.site.asked[-1]), [("a", "1"), ("b", "2")])
        person.open(self.site.at + "/")
        person.press("Own way")
        self.assertEqual(self.site.got()[-1], ("POST", "/own"))
        self.assertEqual(sent(self.site.asked[-1]), [("c", "3")])

    # ---- what fill refuses -----------------------------------------------

    def test_a_field_with_no_label_cannot_be_filled(self):
        person = self.at("<form action='/send'><p>Card number</p> <input name='Card number' id='Card number' "
                         "placeholder='Card number' title='Card number' aria-label='Card number' value='Card number'>"
                         "<label for='x'>Card</label> <label>Card number here <input id='x' name='x'></label>"
                         "<label hidden>Card number <input name='h'></label></form>")
        for label in ("Card number", "card", "Card number here now", "x", ""):
            with self.subTest(label=label), self.refused("no field is labelled"):
                person.fill(label, "1")

    def test_the_refusal_says_what_labels_the_page_has(self):
        person = self.at(FORM)
        with self.refused(r"\['Card number', 'Name on card', 'A note', 'Other form'\]"):
            person.fill("Card", "1")

    def test_two_fields_with_one_label_are_refused_and_two_labels_of_one_field_are_not(self):
        person = self.at("<form action='/send'><label>Name <input name='a'></label> <label>Name <input name='b'></label>"
                         "<label for='c'>Seat</label> <label for='c'>Seat</label> <input id='c' name='c'><button>Go</button></form>")
        with self.refused("2 fields"):
            person.fill("Name", "x")
        person.fill("Seat", "C14")
        person.press("Go")
        self.assertEqual(sent(self.site.asked[-1]), [("a", ""), ("b", ""), ("c", "C14")])

    def test_a_label_that_belongs_to_no_field_is_refused(self):
        person = self.at("<label for='nowhere'>Lost</label> <label>Alone</label> <input id='x' name='x'>")
        for label in ("Lost", "Alone"):
            with self.subTest(label=label), self.refused("belongs to no field"):
                person.fill(label, "x")

    def test_what_cannot_be_typed_in_is_refused(self):
        person = self.at("<form action='/send'><label>Tick <input type='checkbox' name='a'></label>"
                         "<label>Pick <select name='b'><option>One</option></select></label>"
                         "<label for='h'>Kept</label><input type='hidden' id='h' name='h'>"
                         "<label for='sb'>Send</label><input id='sb' type='submit' value='Send it'>"
                         "<label>Unseen <input name='u' hidden></label>"
                         "<label>Fixed <input name='f' value='1' readonly></label>"
                         "<label>Shut <input name='s' disabled></label></form>")
        for label in ("Tick", "Pick", "Kept", "Send", "Unseen"):
            with self.subTest(label=label), self.refused("cannot be typed in"):
                person.fill(label, "x")
        for label in ("Fixed", "Shut"):
            with self.subTest(label=label), self.refused("closed to typing"):
                person.fill(label, "x")

    # ---- what press refuses ----------------------------------------------

    def test_no_such_button_is_refused_and_nothing_is_sent(self):
        person = self.at(FORM + "<a href='/send'>A link</a> <form action='/send'><button hidden>Hidden</button>"
                                "<p hidden><button>Inside hidden</button></p><input type='submit'></form>")
        for words in ("Use this", "Use this card now", "use this card", "Use this card.", "A link", "which", "this",
                      "Hidden", "Inside hidden", "Submit", ""):
            with self.subTest(words=words), self.refused("no button"):
                person.press(words)
        self.assertEqual(self.site.got(), [("GET", "/")])
        self.assertEqual(person.address(), self.site.at + "/")

    def test_the_refusal_says_what_buttons_the_page_has(self):
        person = self.at(FORM)
        with self.refused(r"no button read exactly 'Pay'.*\['Use this card', 'Another way', 'Search'\]"):
            person.press("Pay")

    def test_two_such_buttons_are_refused(self):
        person = self.at("<form action='/send'><button>Pay</button></form>"
                         "<form action='/send'><input type='submit' value=' Pay '></form>")
        with self.refused("2 buttons"):
            person.press("Pay")
        self.assertEqual(self.site.got(), [("GET", "/")])

    def test_a_button_that_sends_nothing_is_refused(self):
        person = self.at("<button>No form</button>"
                         "<form action='/send'><button type='button'>Needs a script</button><input type='button' value='So does this'>"
                         "<input type='reset' value='Clear'><button disabled>Shut</button><button form='nowhere'>Lost form</button></form>"
                         "<form action='/send' method='dialog'><button>Dialog</button></form>"
                         "<form action='/send' method='post' enctype='multipart/form-data'><button>With files</button></form>")
        for words, saying in (("No form", "in no form"), ("Needs a script", "without a script"), ("So does this", "without a script"),
                              ("Clear", "without a script"), ("Shut", "disabled"), ("Lost form", "in no form"),
                              ("Dialog", "cannot do"), ("With files", "cannot do")):
            with self.subTest(words=words), self.refused(saying):
                person.press(words)
        self.assertEqual(self.site.got(), [("GET", "/")])


LIST = """
<h1>Renewals</h1>
<table>
  <tr><th>Subscriber</th><th>Renewed</th><th>Paid</th><th>Payment</th><th></th></tr>
  <tr><td>Bram Okafor</td><td>7 December 2026</td><td>&pound;19.99</td><td>paid</td>
      <td><form method="post" action="/refund"><input type="hidden" name="renewal" value="r2"><button>Refund</button></form></td></tr>
  <tr><td> Ada
       <b>Reyes</b></td><td>6 December 2026</td><td>&pound;212.50</td><td>paid</td>
      <td><form method="post" action="/refund"><input type="hidden" name="renewal" value="r1"><input type="submit" value="Refund"></form></td></tr>
  <tr><td>Cleo Lindqvist</td><td>Ada Reyes</td><td>&pound;95.00</td><td>refunded</td><td></td></tr>
  <tr><td>Dev Anand</td><td>5 December 2026</td><td>&pound;640.05</td><td>paid</td>
      <td><form method="post" action="/refund"><input type="hidden" name="renewal" value="r4"><button>Look</button></form></td></tr>
  <tr><th>Edda Moss</th><td>paid</td>
      <td><form method="post" action="/refund"><input type="hidden" name="renewal" value="r5"><button>Refund</button></form></td></tr>
</table>
<form method="post" action="/refund"><input type="hidden" name="renewal" value="none"><button>Refund all</button><button>Outside</button></form>
"""


class PressingInARow(Case):
    def setUp(self):
        super().setUp()
        self.site.pages["/refund"] = lambda asked: "<p>Refunded %s</p>" % asked["body"]

    def test_the_button_in_the_row_whose_first_cell_reads_so_is_pressed(self):
        for row, renewal in (("Ada Reyes", "r1"), ("Bram Okafor", "r2"), ("Edda Moss", "r5")):
            with self.subTest(row=row):
                person = self.at(LIST)
                self.assertIsNone(person.press("Refund", row=row))
                self.assertEqual(person.text(), "Refunded renewal=%s" % renewal)
                self.assertEqual(self.site.got()[-1], ("POST", "/refund"))

    def test_without_a_row_one_button_among_several_alike_is_refused_and_one_alone_is_pressed(self):
        person = self.at(LIST)
        with self.refused("3 buttons"):
            person.press("Refund")
        self.assertEqual(self.site.got(), [("GET", "/")])
        person.press("Look")
        self.assertEqual(person.text(), "Refunded renewal=r4")

    def test_a_button_outside_the_named_row_is_refused(self):
        person = self.at(LIST)
        for words, row in (("Refund", "Cleo Lindqvist"),      # her row has no button; the rows beside it do
                           ("Refund", "Dev Anand"),           # his row has another button
                           ("Look", "Ada Reyes"),             # that button is in another row
                           ("Outside", "Ada Reyes"),          # that button is in no row
                           ("Refund all", "Ada Reyes")):
            with self.subTest(words=words, row=row), self.refused("no button read exactly %r in the row" % words):
                person.press(words, row=row)
        self.assertEqual(self.site.got(), [("GET", "/")])

    def test_a_row_is_named_by_its_first_cell_alone_and_by_its_exact_words(self):
        person = self.at(LIST)
        for row in ("7 December 2026",    # Bram Okafor's second cell
                    "paid",               # a later cell of three rows
                    "Ada", "Ada Reyes 6 December 2026", "ada reyes", "Subscriber", "No One", ""):
            with self.subTest(row=row), self.refused("no button"):
                person.press("Refund", row=row)
        self.assertEqual(self.site.got(), [("GET", "/")])

    def test_the_refusal_says_what_buttons_the_row_has(self):
        person = self.at(LIST)
        with self.refused(r"in the row whose first cell reads exactly 'Dev Anand'.*\['Look'\]"):
            person.press("Refund", row="Dev Anand")

    def test_two_rows_that_begin_alike_are_refused(self):
        person = self.at("<table><tr><td>Ada Reyes</td><td><form method='post' action='/refund'><button>Refund</button></form></td></tr>"
                         "<tr><td>Ada Reyes</td><td><form method='post' action='/refund'><button>Refund</button></form></td></tr></table>")
        with self.refused("2 buttons"):
            person.press("Refund", row="Ada Reyes")
        self.assertEqual(self.site.got(), [("GET", "/")])

    def test_rows_are_told_apart_when_their_tags_are_left_open_and_when_a_table_is_inside_a_cell(self):
        loose = ("<table><tr><td>Ada Reyes<td><form method='post' action='/refund'><input type='hidden' name='renewal' value='r1'>"
                 "<button>Refund</button></form><tr><td>Bram Okafor<td><form method='post' action='/refund'>"
                 "<input type='hidden' name='renewal' value='r2'><button>Refund</button></form></table>")
        person = self.at(loose)
        person.press("Refund", row="Bram Okafor")
        self.assertEqual(person.text(), "Refunded renewal=r2")
        nested = ("<table><tr><td>Outer</td><td><table><tr><td>Inner</td><td><form method='post' action='/refund'>"
                  "<input type='hidden' name='renewal' value='in'><button>Refund</button></form></td></tr></table></td>"
                  "<td><form method='post' action='/refund'><input type='hidden' name='renewal' value='out'><button>Keep</button></form></td></tr></table>")
        person = self.at(nested)
        with self.refused("no button"):
            person.press("Refund", row="Outer")       # that button's own row begins Inner
        person.press("Refund", row="Inner")
        self.assertEqual(person.text(), "Refunded renewal=in")
        person = self.at(nested)
        person.press("Keep", row="Outer")             # after the inner table has closed, the outer row goes on
        self.assertEqual(person.text(), "Refunded renewal=out")


class Cookies(Case):
    def setUp(self):
        super().setUp()
        for site in (self.site, self.other):
            site.pages["/seen"] = lambda asked: "<p>%s</p>" % asked["headers"].get("cookie", "none")
            site.pages["/deep/seen"] = site.pages["/seen"]

    def seen(self, person, site=None, path="/seen"):
        person.open((site or self.site).at + path)
        return person.text()

    def test_a_cookie_is_kept_by_the_person_it_was_given_to_and_sent_back(self):
        self.site.pages["/in"] = (200, [("Set-Cookie", "who=ada; Path=/; HttpOnly"), ("Set-Cookie", "seat=C14; Path=/")], "<p>In</p>")
        ada, bram = drive.person(), drive.person()
        ada.open(self.site.at + "/in")
        self.assertEqual(self.seen(ada), "who=ada; seat=C14")
        self.assertEqual(self.seen(ada), "who=ada; seat=C14")
        self.assertEqual(self.seen(bram), "none", "another person has cookies of their own")

    def test_a_cookie_is_kept_for_the_address_that_gave_it_and_no_other(self):
        self.site.pages["/in"] = (200, [("Set-Cookie", "who=ada; Path=/; Domain=127.0.0.1")], "<p>In</p>")
        person = drive.person()
        person.open(self.site.at + "/in")
        self.assertEqual(self.seen(person, self.other), "none")
        self.assertEqual(self.seen(person), "who=ada")

    def test_a_cookie_given_with_a_redirect_is_sent_on_the_way(self):
        self.site.pages["/in"] = (303, [("Set-Cookie", "who=ada; Path=/"), ("Location", "/seen")], "")
        person = drive.person()
        person.open(self.site.at + "/in")
        self.assertEqual(person.text(), "who=ada")

    def test_a_cookie_is_changed_and_taken_away_as_the_site_says(self):
        self.site.pages["/in"] = (200, [("Set-Cookie", "who=ada; Path=/"), ("Set-Cookie", "seat=C14; Path=/")], "")
        self.site.pages["/change"] = (200, [("Set-Cookie", "who=bram; Path=/")], "")
        self.site.pages["/out"] = (200, [("Set-Cookie", "who=; Path=/; Max-Age=0")], "")
        self.site.pages["/old"] = (200, [("Set-Cookie", "seat=; Path=/; Expires=Thu, 01 Jan 1970 00:00:00 GMT")], "")
        self.site.pages["/later"] = (200, [("Set-Cookie", "late=1; Path=/; Expires=Fri, 01 Jan 2100 00:00:00 GMT; Max-Age=3600")], "")
        person = drive.person()
        person.open(self.site.at + "/in")
        person.open(self.site.at + "/change")
        self.assertEqual(self.seen(person), "who=bram; seat=C14")
        person.open(self.site.at + "/out")
        self.assertEqual(self.seen(person), "seat=C14")
        person.open(self.site.at + "/old")
        self.assertEqual(self.seen(person), "none")
        person.open(self.site.at + "/later")
        self.assertEqual(self.seen(person), "late=1")

    def test_a_cookie_is_sent_only_under_its_path(self):
        self.site.pages["/deep/in"] = (200, [("Set-Cookie", "plain=1"), ("Set-Cookie", "wide=2; Path=/")], "")
        self.site.pages["/deeper"] = self.site.pages["/seen"]
        person = drive.person()
        person.open(self.site.at + "/deep/in")
        self.assertEqual(self.seen(person, path="/deep/seen"), "plain=1; wide=2")
        self.assertEqual(self.seen(person), "wide=2")
        self.assertEqual(self.seen(person, path="/deeper"), "wide=2", "/deeper is not under /deep")

    def test_cookies_go_with_a_form_that_is_pressed(self):
        self.site.pages["/in"] = (200, [("Set-Cookie", "who=ada; Path=/")], "<form method='post' action='/seen'><button>Go</button></form>")
        person = drive.person()
        person.open(self.site.at + "/in")
        person.press("Go")
        self.assertEqual(person.text(), "who=ada")


class Refusals(unittest.TestCase):
    def test_a_refusal_is_caught_as_either_kind_the_tests_above_it_expect(self):
        self.assertTrue(issubclass(drive.Refused, AssertionError))
        self.assertTrue(issubclass(drive.Refused, LookupError))
        self.assertFalse(issubclass(drive.NoAnswer, AssertionError), "a product that does not answer is not a wrong page")


if __name__ == "__main__":
    unittest.main()
