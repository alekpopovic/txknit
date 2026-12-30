<picture>
  <source media="(prefers-color-scheme: dark)" srcset="branding/github/readme-dark.png">
  <img alt="TxKnit — Named steps. One transaction." src="branding/github/readme-light.png" width="100%">
</picture>

# TxKnit

A planned Go library for composing named database operations in a single transaction. Inspired by Elixir's Ecto.Multi.

**Status** · Design and development kit. The Go implementation starts at task 001. No installable release yet.

## An order in three steps

| Step | Action | Failure behavior |
|---|---|---|
| reserve_stock | Decrement stock only if inventory is sufficient | Return the stock error and stop |
| create_order | Store the order and return a typed order ID | Roll back the reservation |
| record_event | Append an outbox event using that ID | Roll back both writes |

A successful commit makes all three writes durable. A separate worker can deliver the event. If the commit acknowledgement is lost, the caller needs to reconcile the order ID before taking further action.

## Development

[Start here · SR](START-HERE.md) · [Roadmap](ROADMAP.md) · [Progress](PROGRESS.md) · [Design](docs/CONTRACT.md) · [Failure scenarios](docs/FAILURES.md) · [Brand assets](branding/README.md)

Download and open [the board](TxKnit-Board.html) locally for searchable prompts and acceptance checks. The tracker uses Python 3.10+ and its standard library.

```sh
python3 tools/txkit.py check
python3 tools/txkit.py next
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). License selection is pending maintainer approval before distribution as open-source software.
