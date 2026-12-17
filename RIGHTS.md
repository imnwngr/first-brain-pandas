# Rights and publication gate

## Original work

Copyright (c) 2026 Kevin T.N. All rights reserved pending the author's explicit
choice of a public license. Preparing this repository does not grant a new license
to its original code or original annotations. Do not describe it as open source yet.

## Third-party material

Selected Stack Overflow excerpts are stored with post URLs, author display names,
author profile URLs where available, and the content-license values returned by
the Stack Exchange API. Consult `attribution` in `data/fieldmap.db`.

License texts:

- CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

Excerpts have HTML markup removed and whitespace normalized. Interpretive map
annotations and newly authored test examples are identified separately from the
quoted source text. These excerpts' original licenses are not replaced by the
original-work reservation above. Review applicable ShareAlike obligations before
public distribution of adaptations.

No complete Stack Overflow data dump or original third-party source code is bundled.

## Publishing updates to the sample

- Publish only the curated map and its reproducible examples. Keep the surrounding `first_brain_lab` research directory, raw corpus, model experiments, credentials, private logs and machine-specific paths out of the repository.
- Keep user annotations separate from the shared source map. Preserve the attribution and license fields described above for every excerpt.
- Run the [verification steps](.github/workflows/tests.yml) against the sample. Report only the examples checked. They establish neither whole-corpus coverage nor superiority over other products.
