# json-keyfreq

Count how often each key appears in a nested JSON document.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`catalog.json`**

```text
[{"sku":"A","price":3},{"sku":"B","stock":5}]
```

```sh
cd examples
python3 ../cli.py catalog.json
```

```text
{"sku": 2, "price": 1, "stock": 1}
```

The count includes objects inside arrays. Results sort by descending count, then by key, and are printed as JSON for downstream scripts.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
