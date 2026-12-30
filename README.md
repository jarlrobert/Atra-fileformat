# Atra look format

The open file format for looks made with Atra, a film plugin for DaVinci Resolve. One `.atra` file holds one look. A film stock is a file of its own, `.atrastock`.

**Status: draft.** No released version of Atra reads `.atra` files yet.

- [SPEC.md](SPEC.md): looks, `.atra`
- [STOCK.md](STOCK.md): film stocks, `.atrastock`
- [atra.schema.json](atra.schema.json) and [atrastock.schema.json](atrastock.schema.json): JSON Schema for editors and tools
- [atra_check.py](atra_check.py): checks a file, needs only Python 3
- [examples](examples): two looks and a stock to start from

```
python3 atra_check.py examples/harbour-dusk.atra
```

## What is open

The specification, schema, checker and examples are under the MIT licence. You may write programs that read and write `.atra` and `.atrastock` files, also paid ones. The Atra plugin itself, its film model and its built-in stocks are not part of this repository and are not open source.

## Looks you make are yours

You may share or sell the looks and stocks you make. Put your terms in the `license` field. The MIT licence here covers the format, not your looks. Do not name a look after a film maker's product unless you have the right to.
