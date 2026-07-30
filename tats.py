import statistics
import sys
import datetime

def main():
    first = True
    gaps = []  # (days, tat, date) for each tattoo after the first
    for line in sys.stdin:
        l = line.strip()
        elems = l.split()
        ds = elems[0]
        tat = " ".join(elems[1:])
        ds = ds.split('-')
        y, m, d = int(ds[0]), int(ds[1]), int(ds[2])
        if first:
            last = datetime.date(y, m, d)
            print("on {} I got {}".format(last, tat))
            first = False
            continue

        b = datetime.date(y, m, d)
        delta = b - last
        print("on {} after {: 4}d I got a {}".format(b, delta.days, tat))
        gaps.append((delta.days, tat, b))
        last = datetime.date(y, m, d)

    if not gaps:
        return

    days = [g[0] for g in gaps]
    shortest = min(gaps)
    longest = max(gaps)
    since_last = (datetime.date.today() - last).days

    print()
    print("--- stats ---")
    print("tattoos:         {}".format(len(gaps) + 1))
    print("avg gap:         {:.1f}d".format(statistics.mean(days)))
    print("median gap:      {:.1f}d".format(statistics.median(days)))
    print("shortest gap:    {}d (a {}, on {})".format(shortest[0], shortest[1], shortest[2]))
    print("longest gap:     {}d (a {}, on {})".format(longest[0], longest[1], longest[2]))
    print("days since last: {}d (last was a {} on {})".format(since_last, gaps[-1][1], last))

if __name__ == '__main__':
    main()
