"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Readylane: a release gate that survives a restart",
        "subtitle": "A lead records an artifact digest and asks for release. A different "
        "approver decides. Customer cloud: not used.",
        "rows": [
            {
                "label": "Callers (bearer tokens)",
                "color": "gray",
                "boxes": [
                    ("lead", "Lead", "SYN-USER-LEAD", "white"),
                    ("apr", "Approver", "SYN-USER-APPROVER", "white"),
                ],
            },
            {
                "label": "Release gate on 127.0.0.1:8080",
                "color": "blue",
                "chain": True,
                "boxes": [
                    ("new", "POST /v1/changes", None, "blue"),
                    ("ver", "verify", "SHA-256 + byte length\nnot the artifact text", "blue"),
                    ("rel", "release", None, "blue"),
                    ("dec", "decision", "approve or reject\nlead gets 403", "orange"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("db", "SQLite file", "decision kept across restart", "yellow"),
                ],
            },
        ],
        "edges": [
            ("lead", "new", None),
            ("apr", "dec", None),
            ("dec", "db", None),
        ],
        "notes": ["Container proof: the GitHub Actions image job runs the flow, replaces the "
                  "container and reads the same database file. Runs as uid 10001."],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
