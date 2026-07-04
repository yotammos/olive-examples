#!/usr/bin/env python3
"""Triage a slush pile in parallel — Olive SDK demo.

Editorial workflow: five unsolicited submissions came in overnight and an
editor wants a one-line pursue/pass verdict on each before their first
meeting. `submit_job()` returns a `Job` handle immediately without waiting,
so every submission is queued on the network before the first one even
finishes. How much that overlaps in practice depends on live device
availability — with enough idle capacity this approaches the time of your
slowest single job; with less, jobs still queue safely, just closer to
one after another.

    export OLIVE_API_KEY="olv_your_key_here"
    pip install -r requirements.txt

    python batch_summarize.py
"""

from __future__ import annotations

import json
import os
import sys
import time

from olive import AuthError, JobError, OliveClient, RateLimitError

SUBMISSIONS = [
    {
        "title": "Untitled — working title 'The Salt Line'",
        "excerpt": "A marine biologist returns to her hometown to find the tide "
                    "pools she grew up studying have been quietly sold off to a "
                    "resort developer. She has six weeks before the permits clear.",
    },
    {
        "title": "Grandmother's Recipe Box (memoir)",
        "excerpt": "The author inherits a shoebox of handwritten recipe cards and "
                    "uses each one as a chapter to reconstruct her grandmother's "
                    "life across three countries and two wars.",
    },
    {
        "title": "Fifty Shades of Beige (satire)",
        "excerpt": "A satirical corporate memo written entirely in HR-approved "
                    "euphemisms slowly reveals that the company is a cult. Told as "
                    "a series of increasingly unhinged all-staff emails.",
    },
    {
        "title": "The Debt Collectors of Mars",
        "excerpt": "In a Martian colony where currency is measured in oxygen "
                    "credits, a debt collector discovers the colony's founders "
                    "have been quietly rationing the air supply for a decade.",
    },
    {
        "title": "Untitled poetry collection",
        "excerpt": "A collection of forty short poems written from the "
                    "perspective of household objects — a kettle, a doormat, a "
                    "spare key — over the course of a single ordinary day.",
    },
]


def main() -> int:
    api_key = os.environ.get("OLIVE_API_KEY")
    if not api_key:
        print("Set OLIVE_API_KEY first — see the customer portal's API Keys tab.",
              file=sys.stderr)
        return 1

    client = OliveClient(api_key=api_key)

    try:
        started = time.monotonic()

        # Submit every job first — non-blocking, so all five are queued on the
        # network before we wait on any of them.
        jobs = []
        for submission in SUBMISSIONS:
            prompt = (
                "You are a first-pass acquisitions reader. Given this submission "
                "excerpt, respond with exactly one line: 'PURSUE' or 'PASS', a "
                "dash, then a one-sentence reason.\n\n"
                f"Title: {submission['title']}\n"
                f"Excerpt: {submission['excerpt']}"
            )
            job = client.submit_job(
                workload_type="inference",
                input_data=json.dumps({"prompt": prompt, "max_tokens": 60}),
                compute="light",
            )
            jobs.append((submission, job))
            print(f"Queued: {submission['title']}  (job {job.id})", file=sys.stderr)

        print(f"\nAll {len(jobs)} jobs queued — waiting on results...\n",
              file=sys.stderr)

        print("── Triage results ──────────────────────────────────")
        for submission, job in jobs:
            result = job.wait(timeout=120)
            verdict = json.loads(result["output_data"])["text"].strip()
            print(f"{submission['title']}\n  → {verdict}\n")

        elapsed = time.monotonic() - started
        print(f"Triaged {len(jobs)} submissions in {elapsed:.1f}s wall-clock.")
        return 0

    except AuthError:
        print("Auth failed — check that OLIVE_API_KEY is a valid, active key.",
              file=sys.stderr)
        return 1
    except RateLimitError as e:
        print(f"Rate limited — retry after {e.retry_after}s.", file=sys.stderr)
        return 1
    except JobError as e:
        print(f"Job failed: {e}", file=sys.stderr)
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
