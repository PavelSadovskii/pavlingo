#!/bin/bash
cd "$(dirname "$0")"
(sleep 1 && open "http://localhost:8765") &
/opt/homebrew/bin/python3 server.py --port 8765 2>/dev/null || python3 server.py --port 8765
