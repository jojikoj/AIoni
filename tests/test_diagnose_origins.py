"""AIの鬼の診断フォームを本番ドメインから使えるか。外部には接続しない。"""
from http.client import HTTPConnection
from http.server import HTTPServer
import json
import threading
import unittest
from unittest.mock import patch

from api import diagnose


class SiteOrigins(unittest.TestCase):
    def test_diagnosis(self):
        with HTTPServer(("127.0.0.1", 0), diagnose.handler) as server, \
                patch.object(diagnose, "_measure") as measure, \
                patch.object(diagnose, "_verify_turnstile", return_value=True), \
                patch.object(diagnose, "_cache", {}), \
                patch.object(diagnose, "_rate_limited", return_value=False):
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                for origin, allowed in [
                    ("https://ai-oni.jp", True),
                    ("https://www.ai-oni.jp", True),
                    ("http://localhost:8765", True),
                    ("https://ai-oni.com", False),
                    ("https://www.ai-oni.com", False),
                    ("http://ai-oni.jp", False),
                    ("https://ai-oni.jp.example.org", False),
                    ("https://example.org", False),
                    ("", False),
                ]:
                    with self.subTest(origin=origin):
                        con = HTTPConnection(*server.server_address, timeout=4)
                        headers = {"Content-Type": "application/json"}
                        if origin:
                            headers["Origin"] = origin
                        con.request("OPTIONS", "/api/diagnose", headers=headers)
                        resp = con.getresponse()
                        resp.read()
                        self.assertEqual(resp.status, 204)
                        if allowed:
                            self.assertEqual(resp.getheader("Access-Control-Allow-Origin"), origin)
                        measure.reset_mock()
                        diagnose._cache.clear()
                        measure.return_value = ("架空の見本社の試験結果", [], {})
                        payload = json.dumps({"company": "架空の見本社"})
                        con.request("POST", "/api/diagnose", body=payload, headers=headers)
                        resp = con.getresponse()
                        body = json.loads(resp.read())
                        con.close()
                        if allowed:
                            self.assertEqual(resp.getheader("Access-Control-Allow-Origin"), origin)
                            self.assertEqual(resp.status, 200)
                            self.assertEqual(body["summary"], "架空の見本社の試験結果")
                            measure.assert_called_once()
                        else:
                            self.assertEqual(resp.status, 403)
                            measure.assert_not_called()
            finally:
                server.shutdown()
                worker.join()


if __name__ == "__main__":
    unittest.main()
