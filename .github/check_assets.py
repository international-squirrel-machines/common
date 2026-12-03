"""Check the standalone KiCad library text assets without KiCad installed."""
from pathlib import Path
import re

LIB = Path("common/kicad")
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()"]+|\S')


def check(path, roots):
    tokens = TOKEN.findall(path.read_text(encoding="utf-8"))
    if tokens[:1] != ["("] or tokens[1:2] not in [[root] for root in roots]:
        raise ValueError(f"{path}: unexpected root record")
    depth = 0
    for i, token in enumerate(tokens):
        if token == '"':
            raise ValueError(f"{path}: unclosed string")
        if token == "(":
            depth += 1
        elif token == ")":
            depth -= 1
            if depth < 0 or (depth == 0 and i != len(tokens) - 1):
                raise ValueError(f"{path}: unexpected closing delimiter")
    if depth:
        raise ValueError(f"{path}: unclosed record")
    if roots == ("kicad_symbol_lib",):
        if not any(a == "(" and b == "symbol" for a, b in zip(tokens, tokens[1:])):
            raise ValueError(f"{path}: symbol library is empty")


check(LIB / "ISM.kicad_sym", ("kicad_symbol_lib",))
footprints = sorted((LIB / "ISM.pretty").glob("*.kicad_mod"))
if not footprints:
    raise ValueError("ISM.pretty contains no footprints")
for footprint in footprints:
    check(footprint, ("footprint", "module"))
print(f"Checked one symbol library and {len(footprints)} footprint files.")
