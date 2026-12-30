"""Compare a post with pre-screened peer observations at equal exposure."""
import argparse
import json
import math
from statistics import median


def compare(candidate, history, threshold=2.0):
    if not math.isfinite(threshold) or threshold <= 1:
        raise ValueError("Threshold must be finite and greater than 1.")
    if any(n < 0 for n in [candidate, *history]):
        raise ValueError("Counts must be nonnegative.")
    sample = history[:12]
    baseline = median(sample) if sample else None
    result = dict(candidate=candidate, n=len(sample), median=baseline,
                  threshold=threshold, multiple=None, qualifies=None)
    if len(sample) < 5:
        result["reason"] = "Fewer than five comparable posts"
    elif not baseline:
        result["reason"] = "Zero median"
    else:
        ratio = candidate / baseline
        result.update(multiple=ratio, qualifies=ratio >= threshold)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=int)
    parser.add_argument("history", type=int, nargs="*", help="Newest first. Uses up to 12.")
    parser.add_argument("--threshold", type=float, default=2.0)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.candidate, args.history, args.threshold)))
    except ValueError as err:
        parser.error(str(err))
