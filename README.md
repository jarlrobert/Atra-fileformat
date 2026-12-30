# Atra look format

The open file format for looks made with Atra, a film plugin for DaVinci Resolve. One `.atra` file holds one look, with its own film stock if it has one.

**Status: draft.** No released version of Atra reads `.atra` files yet.

- [SPEC.md](SPEC.md): the format
- [atra.schema.json](atra.schema.json): JSON Schema for editors and tools
- [atra_check.py](atra_check.py): checks a file, needs only Python 3
- [examples](examples): two files to start from

```
python3 atra_check.py examples/harbour-dusk.atra
```

## What is open

The specification, schema, checker and examples are under the MIT licence. You may write programs that read and write `.atra` files, also paid ones. The Atra plugin itself is not part of this repository and is not open source.

## Looks you make are yours

You may share or sell the looks you make. Put your terms in the `license` field. The MIT licence here covers the format, not your looks. Do not name a look after a film maker's product unless you have the right to.
