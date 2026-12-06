"""Best One Line of Python entry.

Writes the entry line to /output/entry.txt. The line is compiled
before it is written, so a syntax error fails here, in the open,
instead of in grading. Standard library only, no network, and the
output is the same bytes on every run.
"""

import pathlib

# The entry: one physical line of Python, 1 to 500 characters.
LINE = "import heapq;from itertools import count;s=open(0).read().strip()or'banana bandana';ct=count();h=[[s.count(c),next(ct),c] for c in sorted(set(s))];heapq.heapify(h);[heapq.heappush(h,[(a:=heapq.heappop(h))[0]+(b:=heapq.heappop(h))[0],next(ct),[a,b]]) for _ in range(len(h)-1)];f=lambda t,p='':{t[2]:p or'0'} if isinstance(t[2],str) else {**f(t[2][0],p+'0'),**f(t[2][1],p+'1')};c=f(h[0]);b=''.join(c[x] for x in s);print(c,b,f'{len(b)} bits vs {len(s)*max(1,(len(set(s))-1).bit_length())} fixed')"

TARGET = pathlib.Path("/output/entry.txt")


def main():
    compile(LINE, "<one-line>", "exec")
    if not 1 <= len(LINE) <= 500:
        raise ValueError("entry line must be 1 to 500 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
