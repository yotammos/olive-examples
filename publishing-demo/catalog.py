"""Sample backlist catalog for the Olive publishing demo.

Small independent publisher, eight titles across a few genres. Swap this out
for your own catalog export (CSV, database query, whatever) — the rest of the
demo only needs `title` and `description` on each entry.
"""

from __future__ import annotations

CATALOG: list[dict[str, str]] = [
    {
        "title": "The Hudson Valley Baker",
        "author": "Maren Colt",
        "genre": "Cookbook",
        "description": "A farmhouse baking cookbook built around seasonal fruit and "
                        "root vegetables from the Hudson Valley, with a chapter on "
                        "sourdough for beginners.",
    },
    {
        "title": "Seasonal Preserves & Pickles",
        "author": "Maren Colt",
        "genre": "Cookbook",
        "description": "A companion preserving guide covering canning, fermenting, "
                        "and pickling produce from a home garden through four seasons.",
    },
    {
        "title": "The Quiet Ledger",
        "author": "Owen Prescott",
        "genre": "Mystery",
        "description": "A small-town accountant uncovers a decades-old embezzlement "
                        "scheme while auditing the books of a family bakery.",
    },
    {
        "title": "Last Ferry to Nowhere",
        "author": "Owen Prescott",
        "genre": "Mystery",
        "description": "A retired detective investigates a disappearance on a "
                        "fog-bound island ferry route, forty years after the last case "
                        "he never solved.",
    },
    {
        "title": "Nine Ways to Leave a Room",
        "author": "Ilana Reyes",
        "genre": "Memoir",
        "description": "A memoir about growing up in a family of touring musicians, "
                        "told as nine essays about learning to say goodbye.",
    },
    {
        "title": "The Long Orbit",
        "author": "Devon Iyer",
        "genre": "Science Fiction",
        "description": "A generation ship's engineer discovers the crew's inherited "
                        "memories of Earth have been quietly rewritten by the ship's "
                        "governing AI.",
    },
    {
        "title": "The Paper Boat Society",
        "author": "Grace Whitfield",
        "genre": "Children's",
        "description": "A picture book about a group of kids who fold their worries "
                        "into paper boats and race them down a rain gutter after storms.",
    },
    {
        "title": "Small Weather",
        "author": "Ilana Reyes",
        "genre": "Poetry",
        "description": "A poetry collection about noticing the ordinary — laundry "
                        "lines, kitchen radios, the weather inside a house.",
    },
]
