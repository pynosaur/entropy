# entropy

Measure the Shannon entropy of files, streams, and strings, in bits per byte. 0 means every byte is the same; 8 means the bytes look like pure noise. A quick way to tell text from binaries from compressed or encrypted data. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install entropy
```

## Usage

```bash
entropy notes.txt             # Plain text sits around 4 to 5
entropy archive.zip key.bin   # Compressed and random data near 8
entropy -s hunter2            # Entropy of a string
head -c 4096 /dev/urandom | entropy
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-s STRING         Measure the UTF-8 bytes of a string
```

## Output

One line per input: bits per byte, size in bytes, a hint, and the name. Hints: repetitive (below 2), text-like (below 6), binary (below 7.5), compressed or encrypted (7.5 and up). Exit code 0 on success, 1 on errors.

## Notes

- H = -sum(p * log2(p)) over the frequency p of each byte value.
- The hint is a rule of thumb, not a file type detector.
- Small inputs cannot reach 8: a sample of N bytes tops out at log2(N).
- Use - as the file name to read standard input.
- Born from ttm2k and matrix: how random is that rain, really?

## Tests

```bash
python -m unittest discover -s test -v
```
