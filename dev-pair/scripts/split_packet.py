#!/usr/bin/env python3
"""Split a long markdown document into cap-respecting devpair evidence parts.

devpair caps: ~30k chars for --plan, ~24k per --files entry (the line numbers
devpair adds count), 90k total. Splitting by hand wastes budget and risks a
mid-section cut; this tool packs lines greedily and cuts only before boundary
lines ('### ', '## ', '- [ ]', '| ') so every part is reviewable alone. A
chunk with no usable boundary past its first third keeps growing to the next
boundary rather than producing a sliver part.

Part 1 is packed to --plan-cap (the bigger slot) and the rest to --cap. Parts
are written as <stem>-partN.md with a one-line header; sizes are printed. Feed
them as: --plan <stem>-part1.md --files <stem>-part2.md ... and confirm with a
--dry-run that coverage is complete before paying.

Exit 1 if any part still exceeds its slot (a single line longer than the cap
cannot be split - raise --cap or pre-wrap the line).

Usage:
  python split_packet.py PLAN.md --out-dir parts --cap 21000 --plan-cap 27000
"""
import argparse
import os
import sys

BOUNDARY = ("### ", "## ", "- [ ]", "| ")


def size(chunk):
    return sum(len(x) + 1 for x in chunk)


def pack(lines, cap):
    parts, cur = [], []
    for ln in lines:
        cur.append(ln)
        if size(cur) > cap:
            cut = max((k for k, x in enumerate(cur)
                       if x.startswith(BOUNDARY) and k > len(cur) // 3),
                      default=0)
            if cut:
                parts.append(cur[:cut])
                cur = cur[cut:]
    if cur:
        parts.append(cur)
    return parts


def main(argv=None):
    ap = argparse.ArgumentParser(description="split a markdown doc into devpair-sized parts")
    ap.add_argument("doc", help="the markdown file to split")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--cap", type=int, default=21000,
                    help="max chars per part, parts 2..n (--files slot caps at 24k)")
    ap.add_argument("--plan-cap", type=int, default=27000,
                    help="max chars for part 1 (--plan slot caps at 30k)")
    args = ap.parse_args(argv)

    with open(args.doc, encoding="utf-8") as f:
        lines = f.read().splitlines()
    if not lines:
        ap.error("empty document")
    stem = os.path.splitext(os.path.basename(args.doc))[0]

    first = pack(lines, args.plan_cap)[0]
    parts = [first] + pack(lines[len(first):], args.cap)

    os.makedirs(args.out_dir, exist_ok=True)
    over = []
    for i, chunk in enumerate(parts, 1):
        body = "\n".join(chunk) + "\n"
        header = f"# {stem} - part {i} of {len(parts)}\n\n" if len(parts) > 1 else ""
        n = len(header) + len(body)
        cap = args.plan_cap if i == 1 else args.cap
        if n > cap:
            over.append(i)
        path = os.path.join(args.out_dir, f"{stem}-part{i}.md")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(header + body)
        print(f"{path} {n}")
    if over:
        print(f"OVER CAP: parts {over} exceed their slot - raise --cap/--plan-cap "
              f"or pre-wrap the long line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
