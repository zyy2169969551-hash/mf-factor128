"""Factor up to 128 integers < 2^62: deterministic Miller-Rabin + Pollard rho."""
import sys, os, random
from math import gcd

SMALL = [2,3,5,7,11,13,17,19,23,29,31,37]  # trial division strips easy factors first

def is_prime(n):
    if n < 2: return False
    for p in SMALL:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in [2,3,5,7,11,13,17]:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    rng = random.Random(12345 + n % 1000003)
    while True:
        y = rng.randrange(1, n); c = rng.randrange(1, n); m = 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y*y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r-k)):
                    y = (y*y + c) % n
                    q = q * abs(x-y) % n
                g = gcd(q, n); k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys*ys + c) % n
                g = gcd(abs(x-ys), n)
        if g != n: return g

def factor(n, out):
    if n == 1: return
    if is_prime(n): out.append(n); return
    d = rho(n); factor(d, out); factor(n//d, out)

def solve(data):
    nums = list(map(int, data.split()))
    if not nums: return ""
    n, xs = nums[0], nums[1:1+nums[0]]
    lines = []
    for x in xs:
        out = []
        for p in SMALL:
            while x % p == 0: out.append(p); x //= p
        if x > 1: factor(x, out)
        out.sort(); lines.append(" ".join(map(str, out)))
    return "\n".join(lines) + "\n"

def main():
    # Support /input/<id>.in -> /output/<id>.out and stdin/stdout sample mode.
    import glob
    ins = sorted(glob.glob("/input/*.in"))
    if ins and not sys.stdin.isatty():
        data = sys.stdin.read()
        if data.strip():
            sys.stdout.write(solve(data)); return
    if ins:
        os.makedirs("/output", exist_ok=True)
        for path in ins:
            base = os.path.basename(path)[:-3]
            open(f"/output/{base}.out", "w").write(solve(open(path).read()))
    else:
        sys.stdout.write(solve(sys.stdin.read()))

if __name__ == "__main__":
    main()
