
import re, csv, collections, sys

LOG_PATTERN = re.compile(r'^(?P<ip>\d+\.\d+\.\d+\.\d+)\s')

def parse_log(path):
    counts = collections.Counter()
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            m = LOG_PATTERN.match(line)
            if m:
                counts[m.group('ip')] += 1
    return counts

def save_counts_to_csv(counts, out_path):
    with open(out_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['ip','count'])
        for ip, c in counts.most_common():
            w.writerow([ip, c])

def top_n(counts, n=5):
    return counts.most_common(n)

if __name__ == "__main__":
    log_path = sys.argv[1] if len(sys.argv) > 1 else "access.log"
    out_csv = sys.argv[2] if len(sys.argv) > 2 else "counts.csv"
    counts = parse_log(log_path)
    save_counts_to_csv(counts, out_csv)
    print("Top 5 IPs:", top_n(counts, 5))
