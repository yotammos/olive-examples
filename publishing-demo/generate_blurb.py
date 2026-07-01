#!/usr/bin/env python3
"""Generate back-cover copy for a manuscript — Olive SDK demo.

Marketing workflow: an editor has a title, a genre, and a one-line pitch, and
needs a back-cover blurb plus a short author bio for the jacket. Two
`client.inference()` calls, no infrastructure to run.

    export OLIVE_API_KEY="olv_your_key_here"
    pip install -r requirements.txt

    python generate_blurb.py
    python generate_blurb.py --title "The Long Orbit" --genre "Science Fiction" \
        --description "A generation ship's engineer discovers the crew's inherited
        memories of Earth have been rewritten by the ship's governing AI." \
        --author "Devon Iyer"
"""

from __future__ import annotations

import argparse
import os
import sys

from olive import AuthError, JobError, OliveClient, RateLimitError

DEFAULT_TITLE = "The Hudson Valley Baker"
DEFAULT_GENRE = "Cookbook"
DEFAULT_AUTHOR = "Maren Colt"
DEFAULT_DESCRIPTION = (
    "A farmhouse baking cookbook built around seasonal fruit and root "
    "vegetables from the Hudson Valley, with a chapter on sourdough for "
    "beginners."
)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--title", default=DEFAULT_TITLE)
    p.add_argument("--genre", default=DEFAULT_GENRE)
    p.add_argument("--author", default=DEFAULT_AUTHOR)
    p.add_argument("--description", default=DEFAULT_DESCRIPTION)
    return p.parse_args()


def main() -> int:
    args = parse_args()

    api_key = os.environ.get("OLIVE_API_KEY")
    if not api_key:
        print("Set OLIVE_API_KEY first — see the customer portal's API Keys tab.",
              file=sys.stderr)
        return 1

    client = OliveClient(api_key=api_key)

    blurb_prompt = (
        f"Write a punchy back-cover blurb (100-120 words) for a {args.genre} "
        f"book titled \"{args.title}\". Pitch: {args.description} "
        "Hook the reader in the first sentence. No spoilers, no clichés like "
        "'in a world where'."
    )
    bio_prompt = (
        f"Write a short author bio (40-60 words) for {args.author}, who "
        f"writes {args.genre.lower()} and just published \"{args.title}\". "
        "Third person, warm but not gushing, suitable for a book jacket."
    )

    try:
        print(f"Generating jacket copy for \"{args.title}\"...\n", file=sys.stderr)

        blurb = client.inference(blurb_prompt, max_tokens=220, temperature=0.8)
        bio = client.inference(bio_prompt, max_tokens=120, temperature=0.7)

        print("── Back-cover blurb ──────────────────────────────")
        print(blurb.strip())
        print("\n── Author bio ─────────────────────────────────────")
        print(bio.strip())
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
