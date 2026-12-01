# vCard Tidy

Find duplicate contacts and consolidate cards without uploading your address book.

<p align="center"><img src="assets/banner.svg" alt="vCard Tidy animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Address-book exports often contain repeated people with slightly different fields. Comparing large VCF files by hand is slow and error-prone.

## Features

- Unfolds continuation lines before parsing properties.
- Matches cards by normalized email addresses and phone digits.
- Merges non-conflicting properties while preserving original lines.
- Writes a separate output file; the source is never modified.

## Run

Python 3.10+; no third-party runtime packages.

```bash
python3 main.py --help
python3 main.py contacts.vcf --report
python3 main.py contacts.vcf --dedupe --output cleaned.vcf
python3 -m unittest discover -s tests -v
```

## Example

```text
Cards read: 42
Duplicate groups: 3
Cards after merge: 39
```

## Scope

Matching is conservative and based on email/phone equality. It does not fuzzy-match names or resolve conflicting values automatically; review the output before importing it.

All processing is local. Input files are read-only; output is written only when an explicit output path is supplied.

## Layout

```text
main.py  tests/test_main.py  assets/banner.svg  LICENSE
```

## Contributing

Add a small fixture and a regression test for each new rule. Unsupported syntax should produce a clear limitation rather than a guessed result.

## License

MIT. See [LICENSE](LICENSE).

More independent tools: [error404dt.ir](https://error404dt.ir).
