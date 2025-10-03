import argparse, os

def count_file(path: str):
    with open(path, "rb") as f:
        data = f.read()
    bytes_ = len(data)
    text = data.decode("utf-8", errors="replace")
    # Count lines: number of '\n' plus 1 if file doesn't end with newline and not empty
    lines = text.count("\n") + (0 if text.endswith("\n") or text == "" else 1)
    words = len(text.split())
    return lines, words, bytes_

def main():
    ap = argparse.ArgumentParser(prog="tinywc", description="Tiny word counter (mini wc)")
    ap.add_argument("path", help="Path to a text file")
    args = ap.parse_args()

    if not os.path.isfile(args.path):
        ap.error(f"file not found: {args.path}")

    l, w, b = count_file(args.path)
    print(f"{l} lines  {w} words  {b} bytes  {args.path}")

if __name__ == "__main__":
    main()
