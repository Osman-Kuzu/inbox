import socket
import subprocess
import tempfile
import time
import unittest
import urllib.request
from pathlib import Path


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


class InboxTest(unittest.TestCase):
    def test_writes_body(self):
        here = Path(__file__).resolve().parent
        port = free_port()
        with tempfile.TemporaryDirectory() as d:
            proc = subprocess.Popen(
                ["python", str(here / "inbox.py"), "--port", str(port), "--once"],
                cwd=d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            )
            deadline = time.time() + 5
            while time.time() < deadline:
                try:
                    urllib.request.urlopen(
                        urllib.request.Request(
                            "http://127.0.0.1:%d/hook" % port,
                            data=b"hello-body",
                            method="POST",
                        ),
                        timeout=1,
                    )
                    break
                except Exception:
                    time.sleep(0.05)
            out = proc.stdout.read() if proc.wait(timeout=5) == 0 else ""
            files = list(Path(d, "inbox").glob("req-*.txt"))
            self.assertEqual(len(files), 1)
            self.assertEqual(files[0].read_text(encoding="utf-8"), "hello-body")
            self.assertIn("req-1.txt", out)


if __name__ == "__main__":
    unittest.main()
