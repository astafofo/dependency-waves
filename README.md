# dependency-waves

Group build targets into parallel stages and flag blocked targets.

## Quick start

Python 3.12 with the standard library. Review the source before use.
From the project root, in a Unix-like shell, run

```sh
python3 src/main.py < examples/sample.json
```

## How it works

Input maps target names to lists of prerequisites. At each wave remove all targets whose prerequisites finished in earlier waves. Return waves of sorted names, sorted blocked targets including cycles and their dependents, and sorted unique missing names. Duplicate edges count once.

## Example input

```json
{
  "test": [
    "build"
  ],
  "build": [
    "lint"
  ],
  "lint": [],
  "docs": []
}
```

## Expected output

```json
{
  "waves": [
    [
      "docs",
      "lint"
    ],
    [
      "build"
    ],
    [
      "test"
    ]
  ],
  "blocked": [],
  "missing": []
}
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The suite checks 10 cases, including malformed JSON.
Malformed JSON should exit with status 2 and leave standard output empty.

## Scope

Use the input structure above. The tool reads one document into memory.
The examples use synthetic data. Inputs outside the documented schema are unsupported.

The CLI is in `src/main.py`. The calculation is in `src/tool.py`.
AI-assisted implementation generated through ASTAFOFO Forge.
