# Check

Grader-style local test, 14 Dec 2026.

Setup: `main.py` copied alone to a temporary bot directory, folder chmod
0555 and file chmod 0444 (read-only), output directory separate and
writable. Run twice as user `nobody` from cwd `/` with
`MAKEFUN_OUTPUT_DIR` pointing at the same output directory:

```sh
sudo -u nobody env MAKEFUN_OUTPUT_DIR=<out> python3 -P -s <bot>/main.py
```

Results:

- Run 1: exit 0.
- Run 2: exit 0.
- Output byte-identical across both runs (`cmp` clean), sha256
  `f6513262ff1a152f9c13511f635ffe1067914f5e21fecad17760cd53c6cd0490`.
- `entry.txt` is 148 bytes, one line, 145 characters excluding the
  trailing newline — inside the 1-200 character gate.
- Content exactly:

> I rang at 7:00, you threw me into the laundry hamper, so I've been
> beeping into your gym socks for an hour — I'm not broken, I'm trapped
> on duty.

`main.py` is stdlib-only (`os`), tries `$MAKEFUN_OUTPUT_DIR/entry.txt`,
then `/output/entry.txt`, then the script directory, each guarded by
`try/except OSError`, and never deletes `/output`.
