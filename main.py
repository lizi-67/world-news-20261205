from pathlib import Path

src = Path(__file__).with_name("entry-source.png")
data = src.read_bytes()

out = Path("/output/entry.png")
try:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
except OSError:
    out = Path("output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
