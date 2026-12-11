# inbox

A public request bin keeps other people's payloads. inbox listens on `127.0.0.1` only, writes each body to a file, and prints the path.

```
python inbox.py --port 8765 --once
```

A POST of `hello-body` to `http://127.0.0.1:8765/hook` produced:

```
inbox: listening 127.0.0.1:8765
inbox: inbox\req-1.txt
```

The file `inbox/req-1.txt` contained `hello-body`. `--once` exits after one request. Without `--once` it keeps listening. It does not bind any other address.

```
python -m unittest test_inbox.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): saving the request headers next to the body.
