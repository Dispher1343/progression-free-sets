"""Check every supplied witness and optionally the original numerical baseline."""
import csv, hashlib, itertools, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent

def need(ok, message):
    if not ok:
        raise ValueError(message)

def witnesses():
    answers = {}
    for line in (R/'sets.txt').read_text().splitlines():
        tag, *rest = line.split()
        k, end = map(int, re.fullmatch(r'a\((\d+)\)<=(\d+)', tag).groups())
        a = tuple(map(int, rest))
        need(k not in answers and len(a) == k and a[0] == 1 and a[-1] == end, k)
        need(tuple(sorted(set(a))) == a, k)
        answers[k] = a
    return answers

def valid(a):
    s = set(a)
    return all((x+z)%2 or (x+z)//2 not in s for x,z in itertools.combinations(a,2))

if __name__ == '__main__':
    sets = witnesses()
    rows = list(csv.DictReader((R/'comparison.csv').open()))
    need(len(sets) == len(rows) == 388 and [int(r['k']) for r in rows] == sorted(sets), 'index')
    if len(sys.argv)>1:
        b = Path(sys.argv[1]).read_bytes()
        need(hashlib.sha256(b).hexdigest() == 'f8384ff6d63f9b88f157836fff9fc6aaddd003c9f702689e6585d1a06f21715f', 'different snapshot')
        baseline = {int(k):int(m) for k,m,*_ in (s.split() for s in b.splitlines())}
    first = second = 0
    for row in rows:
        k,old,prev,end,saving = map(int,row.values())
        need(end <= prev <= old and old-end == saving > 0, k)
        need(sets[k][-1] == end and valid(sets[k]), k)
        if len(sys.argv)>1:
            need(old == baseline[k], k)
        first += prev < old
        second += end < prev
    need((first,second) == (356,201), 'counts')
    print('PASS: 388 distinct improved sizes, all endpoint pairs checked.')
