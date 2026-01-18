#CONTROL: parser args, coordinates flow, exits cleanly
import logging
import argparse
import os
from utils import hello, list_files, read_lines, parse_numbers, compute_stats

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
    )

def parse_args():
    p = argparse.ArgumentParser(description="Number Analyzer (refactored)")
    p.add_argument("--in", dest="infile", default="data.txt", help="input filename(default: data.txt)")
    p.add_argument("--out", dest="outfile", default = "summary.txt", help="Output filename (default: summary.txt)")
    p.add_argument("--quiet", action="store_true", help="Hide extra prints (show only results/errors)")
    return p.parse_args()
    

def write_summary(stats, outfile):
    with open(outfile, "w") as f:
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")

def main():
    args = parse_args()

    if args.quiet:
        logging.getLogger().setLevel(logging.ERROR) #when quite
    else:
        logging.getLogger().setLevel(logging.INFO)

    if not os.path.exists(args.infile):
        logging.error("File not found: %s", args.infile)
        return
    logging.info("File exist: %s", args.infile)

    lines = read_lines(args.infile)
    if not args.quiet:
        logging.info("Reading file contents:")
        logging.info(lines)
    if not lines:
        logging.error("File is empty: %s", args.infile)
    else:
        numbers, skipped = parse_numbers(lines)
        logging.info("converted number:%s", numbers)
        logging.info("Skipped lines:%s", skipped)

    if not numbers:
        logging.error("No valid numbers found to analyze in: %s", args.infile)
        return
            
    stats = compute_stats(numbers)

    if not args.quiet:
        logging.info("Count=%s Sum=%s Min=%s Max=%s Avg=%s Skipped=%s",
                     stats["Count"],
                     stats["Sum"],
                     stats["Min"],
                     stats["Max"],
                     stats["Average"],
                     skipped
                     )
    write_summary(stats, args.outfile)
    logging.info("Saved to: %s", args.outfile)


if __name__ == "__main__":
    main()
