# 1st Brain: Pandas Map

**One problem node. Several mechanisms. Different tasks and consequences.**

A small, inspectable example of organizing existing information into a queryable
map. Pandas joins are the demonstration domain, not a limit of the idea.
This is not a new language model, a complete Pandas knowledge base, or a benchmark
claim against another product.

## Try it

Python 3.10+; the map inspector uses only the standard library:

```sh
python tools/inspect_map.py row_growth
python tools/inspect_map.py occurrence --budget 12
python tools/inspect_map.py row_growth --html output/demo.html
python -m unittest discover -s tests -v
```

For executable Pandas examples:

```sh
python -m pip install -r requirements-test.txt
python tools/check_examples.py
```

The bundled SQLite database includes a 28-node demonstration map, links and seven
attributed source excerpts. It does not bundle the larger question/comment corpus,
model weights, private research logs, credentials, or personal knowledge stores.

## What changes when you open a node?

Opening `row_growth` exposes the desired output, key multiplicity, candidate
mechanisms, assumptions, questions and source evidence. It does not merely suggest
removing duplicates. Two left rows and three right rows with one shared key can
legitimately produce six pairs. Keeping two rows or one row changes what is retained.

The source authors already explain many of these mechanisms. This project makes a
small set of those relationships explicit and navigable; it does not claim to have
invented them. The map annotations were authored and checked against sources by an
AI assistant, not independently certified by domain experts.

## One keyword, several dimensions of understanding

The fieldmap organizes more than additional text containing the same keyword.
It exposes **different reference frames for understanding the same concept**.
For example, `merge` can be examined through:

| Reference frame | Question it opens |
| --- | --- |
| Purpose | What should the operation achieve, and what should one output row represent? |
| Identity | What makes two records refer to the same entity? |
| Mechanism | How are matching rows combined? |
| Conditions | Under which key, ordering and cardinality assumptions is this operation appropriate? |
| Consequences | Which information is retained, multiplied or discarded? |
| Evidence | Which source supports a relationship, and what remains an interpretation? |

Here, a **dimension** means a semantic perspective or reference frame, not
necessarily an independent mathematical axis. A single keyword can be an entry
point into several such frames. A reference frame is not merely another keyword:
the relationship and its applicability must be made explicit.

In this sample, the entry node is `row_growth`, rather than a general-purpose
`merge` search engine. Following its mapped links lets a reader distinguish
keeping all matching pairs, selecting a right-side record for each left row,
pairing occurrences, and checking a cardinality contract. These are different
questions and operations, not interchangeable answers to the word `merge`.

**The current implementation reveals structure in existing information; it does
not automatically generate new, correct knowledge.** It traverses authored links.
It does not autonomously discover reference frames, infer missing relationships,
or guarantee that a proposed connection is true. The six perspectives above
describe how to read the example, not six separately implemented reasoning engines.

The practical workflow is: **question → relevant frame → mechanism and conditions
→ example → source**. A note-taking or second-brain system can also encode these
relationships. The contribution illustrated here is their explicit organization
and traversal, not proof of superiority over other tools.

## Mapping quality matters

A correctly functioning traversal can retrieve incorrect knowledge when the map
contains incorrect links. Review the source, meaning and applicability of each
link. Conversely, correct links do not excuse a traversal that drops qualifications
or applies a mechanism outside its conditions. Evaluate map construction and map
operation separately.

Exact quotation checks establish provenance, **not** semantic truth. Votes and
accepted answers are not universal correctness labels.

## Extending the example

The SQLite `nodes`, `edges`, `evidence` and `attribution` tables can be extended to
new problems and reference frames. Preserve citations, state missing conditions,
and add a test before treating a proposed link as reliable. See
[the mapping guide](docs/MAPPING.md).

Per-user overlays, automated semantic extraction, an editing UI and production
multi-user permissions are **not implemented**. For now, experiment with a separate
copy of the map rather than silently altering the shared example.

## Scope and rights

Original code and original annotations have no public reuse license granted yet;
see [RIGHTS.md](RIGHTS.md). Third-party excerpts retain their stated CC BY-SA
licenses and attribution in the database. Publication does not grant a permissive
license to the original work. This is a source-visible demonstration, not an
open-source license grant.

Structure: `DIPOD/` traversal; `data/` SQLite map; `docs/` methodology;
`tools/` commands; `tests/` checks. No network or model is needed to inspect it.
