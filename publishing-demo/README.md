# Olive for Publishing — a working demo

Three small, runnable scripts that show what a publisher can do with the
[Olive](https://olivecompute.com) Python SDK, built around a sample backlist
catalog. No infrastructure to stand up — just an API key and `pip install`.

| Script | Workflow | Olive feature |
|---|---|---|
| [`generate_blurb.py`](generate_blurb.py) | Marketing: write back-cover copy + an author bio for a new title | `client.inference()` |
| [`catalog_search.py`](catalog_search.py) | Acquisitions: find backlist titles that read like a new pitch | `client.embeddings()` |
| [`batch_summarize.py`](batch_summarize.py) | Editorial: triage a slush pile of submissions in parallel | `client.submit_job()` + `Job.wait()` |

## Setup

```bash
pip install -r requirements.txt

export OLIVE_API_KEY="olv_your_key_here"   # customer portal → API Keys tab
```

Get a key at [olivecompute.com/customer](https://olivecompute.com/customer).
The full API reference is at [olivecompute.com/docs](https://olivecompute.com/docs).

## Run it

```bash
# Generate jacket copy for the sample title, or pass your own
python generate_blurb.py
python generate_blurb.py --title "The Long Orbit" --genre "Science Fiction" \
    --author "Devon Iyer" --description "A generation ship engineer discovers
    the crew's inherited memories of Earth have been rewritten by the ship's AI."

# Search the sample catalog by pitch/description
python catalog_search.py "a cozy mystery set in a small coastal town"

# Triage five sample slush-pile submissions in parallel
python batch_summarize.py
```

Every script is self-contained and reads its API key from `OLIVE_API_KEY` —
copy one file into your own project and it works as-is.

`catalog.py` holds the sample backlist (eight titles, three genres). Swap in
your own catalog export — every script that reads it only needs a `title`
and a `description` per entry.

## Why this shape

`generate_blurb.py` and `catalog_search.py` block until a result comes back —
fine for one-off, interactive use. `batch_summarize.py` submits all of its
jobs before waiting on any of them, so every submission is queued on the
network up front instead of one after another; the script prints total
wall-clock time so you can see how much that overlapped on the day you ran
it. How much overlap you actually get depends on live device availability —
that's the pattern to reach for whenever you have a batch of independent
work rather than a single call, regardless of how much the network happens
to parallelize it in the moment.
