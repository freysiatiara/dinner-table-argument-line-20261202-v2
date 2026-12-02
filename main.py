"""Write the dinner-table argument line to the output entry file.

The program writes one plain-text sentence, a single line, to
<output dir>/entry.txt, using MAKEFUN_OUTPUT_DIR when set and
./output otherwise.
"""

import os

ENTRY_TEXT = "Blowing out birthday candles is just spitting on the cake and calling it tradition."

def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == ENTRY_TEXT.encode("utf-8")
    return path


write_entry()
