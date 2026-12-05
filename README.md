# ISM KiCad library

Shared ISM symbol and footprint libraries live under [kicad/](kicad/README.md). Device repos consume this library via a pinned checkout symlinked as `common/` (see `case` and `cpu`), so paths resolve as `common/kicad/…`. This repository checks the exported assets offline. Board-level ERC and DRC stay in the hardware repositories.

Imported from the pinned hardware repository. Historical commits retain source IDs in `Source-commit` trailers.

[Original common at the migration revision](https://github.com/squirelworks/international-squirrel-machines/tree/80413a16e998a8346da3adf542d6badb1a64caca/common)
