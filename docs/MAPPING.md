# Mapping and interpretation

The map separates a phenomenon from desired outcomes, mechanism candidates and
conditions. I/P/O/D labels in this small example mean input, process, output and
retained definitions/assumptions. They are annotation roles, not a mathematical
proof that a causal model is complete.

Before adding a link:

1. Identify a source and preserve its attribution/license.
2. Distinguish the source claim from your interpretation.
3. State the applicable keys, join type, ordering and desired output.
4. Do not infer business identity from equal strings alone.
5. Keep unsupported roles as questions instead of filling them with guesses.
6. Add a reproducible example and a counterexample or boundary condition.
7. Review how changes affect downstream paths.

The public sample is a subset of a local research collection. Only this core was
annotated; it is not evidence that a whole corpus was automatically understood.
Traversal tests check mechanics. Pandas examples check specific synthetic inputs,
not all versions, data types, null-key behavior, or possible business goals.

SQLite schema: `nodes(id,label,type,payload)`,
`edges(source,target,relation,evidence,status)`,
`evidence(id,post,quote,interpretation)`, and
`attribution(post,url,author,author_url,license)`.
