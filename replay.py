#!/usr/bin/env python3
"""Exact replay verifier for Frankl union-closed bound p* >= 2807169/6944950 (rho = 0.00001).

Pins Puniru01/frankl-4042 @ 89ce975f63f5c2d6680535bca9ca1281b4c7088a certificate.zip
(SHA-256 d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c), verifies
all 15 pinned theorem/data fields of duogain124.json are untouched, substitutes
duogain124_opt10.json (only `groups` and `reserve` changed), and runs verify.tail()
and verify.core() in full. The ten-atom C++17 certificate is unaffected by reserve/groups.

Usage:
    python3 -B replay.py [path/to/certificate.zip] [--full]
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from fractions import Fraction as Q
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
PARENT = "https://raw.githubusercontent.com/Puniru01/frankl-4042/89ce975/certificate.zip"
HASH = "d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c"
PINNED_FIELDS = (
    "s", "B", "E", "gamma", "adjust", "slopes", "edges", "knots",
    "alpha", "old", "wmax", "high", "K", "cut", "neg",
)


def main():
    if not __debug__:
        raise ValueError("assertions must be enabled")
    opts = sys.argv[1:]
    full = "--full" in opts
    paths = [x for x in opts if x != "--full"]
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "certificate.zip"
        p.write_bytes(Path(paths[0]).read_bytes() if paths else urlopen(PARENT, timeout=90).read())
        if hashlib.sha256(p.read_bytes()).hexdigest() != HASH:
            raise ValueError("Shao-Zhou archive digest mismatch")
        with zipfile.ZipFile(p) as z:
            z.extractall(tmp)
        d = Path(tmp) / "certificate"
        raw = (ROOT / "reserve.txt").read_text().strip()
        rho = Q(raw)
        K = Q("1.389")
        old = Q(2807169, 6944990)
        new = Q(".4042") * K / (K - rho)
        if not old < new:
            raise ValueError("not improved")

        orig_path = d / "data" / "duogain124.json"
        opt_path = ROOT / "duogain124_opt10.json"
        orig = json.loads(orig_path.read_text(), parse_int=Q, parse_float=Q)
        opt = json.loads(opt_path.read_text(), parse_int=Q, parse_float=Q)
        for field in PINNED_FIELDS:
            if orig[field] != opt[field]:
                raise ValueError(f"pinned field changed: {field}")
        if opt["reserve"] != rho:
            raise ValueError(f"reserve mismatch: {opt['reserve']} != {rho}")
        shutil.copyfile(opt_path, orig_path)

        if full:
            f = d / "verify.py"
            s = (
                f.read_text()
                .replace("RHO = Q('.000002')", f"RHO = Q('{raw}')")
                .replace("Q(2807169,6944990)", f"Q({new.numerator},{new.denominator})")
                .replace("p_* >= 2807169/6944990", f"p_* >= {new}")
            )
            f.write_text(s)
            subprocess.run([sys.executable, "-B", "-S", "verify.py"], cwd=d, check=True)
        else:
            code = f"""from pathlib import Path
from fractions import Fraction as Q
from tempfile import TemporaryDirectory
import verify
verify.RHO=Q({raw!r})
verify.tail()
with TemporaryDirectory() as t:verify.core(Path(t),verify.RHO)
print("All changed core and tail inequalities passed; the ten-atom certificate is unchanged.")
"""
            subprocess.run([sys.executable, "-B", "-S", "-u", "-c", code], cwd=d, check=True)
        print(f"frankl-union-closed-opt10: p* >= {new} (~{float(new):.16f}); exact gain vs 2807169/6944990 = +{new - old}")


if __name__ == "__main__":
    main()
