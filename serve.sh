#!/usr/bin/env bash
# Serve the docs locally with live-reload → http://127.0.0.1:8000
# Search, navigation, dark mode — everything works (it's a real localhost server).
# Press Ctrl-C to stop.
cd "$(dirname "$0")" || exit 1
exec .venv/bin/mkdocs serve
