"""Build a copy of the human atlas with a Z-Translate table. See README.md."""
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
VI = "Tiếng Việt"


def glossary():
    """Join by exact English term. The source CSV wraps each record in quotes."""
    with (HERE / "vi.tsv").open(encoding="utf-8", newline="") as src:
        reader = csv.reader(src, delimiter="\t")
        if next(reader) != ["English", VI]:
            raise ValueError("Unexpected translation header")
        labels = {}
        for en, vi in reader:
            if en in labels or not en.strip() or not vi.strip() or any(
                c in en + vi for c in ";\n\r"
            ):
                raise ValueError(f"Invalid or duplicate translation for {en!r}")
            labels[en] = vi
    with (HERE.parent / "TA2.csv").open(encoding="utf-8-sig", newline="") as src:
        records = (row[0].split(";") for row in csv.reader(src) if row)
        keys = [row[1] for row in records if row[0] != "TA2ID" and row[1]]
    if len(keys) != len(labels) or set(keys) != set(labels):
        raise ValueError("Glossary and TA2.csv have different English keys")
    return labels


def extend_table(text, labels):
    """Preserve NAVIDs, existing translations and order. Ignore numeric TA2 IDs."""
    header, *rows = [line.split(";") for line in text.splitlines() if line.strip()]
    if header[0] not in ("NAVID", "English") or "English" not in header:
        raise ValueError("Expected NAVID or English keys and an English column")
    if VI in header or "Vietnamese" in header:
        raise ValueError("This table already includes Vietnamese")
    en = header.index("English")
    legacy = header[0] == "English"
    prefix = ["NAVID"] if legacy else []
    result = [";".join(prefix + header + [VI])]
    seen = set()
    count = 0
    for row in rows:
        if len(row) != len(header) or not row[0] or row[0] in seen:
            raise ValueError(f"Invalid or duplicate key {row[0]!r}")
        seen.add(row[0])
        name = row[en]
        count += name in labels
        key_prefix = [row[0]] if legacy else []
        result.append(";".join(key_prefix + row + [labels.get(name, name or row[0])]))
    if not count:
        raise ValueError("No matching English names")
    return "\n".join(result), count, len(rows)


def build(output):
    import bpy

    if output.exists() or output.suffix.lower() != ".blend":
        raise ValueError("Choose a new .blend path")
    texts = bpy.data.texts
    current = texts.get("0.Translations")
    source = current or texts.get("Translations")
    if source is None:
        raise ValueError("Open an atlas with 0.Translations or Translations first")
    body, matches, total = extend_table(source.as_string(), glossary())
    if current is None:
        # The old template uses English data names. The visible names of its
        # numbered collections are more current than their English properties.
        for col in bpy.data.collections:
            if "NAVID" not in col:
                col["NAVID"] = col.name
        current = texts.new("0.Translations")
    current.from_string(body)
    current.use_fake_user = True
    current.cursor_set(0)
    print(f"Vietnamese: {matches}/{total} exact matches. Other names use English.")
    result = bpy.ops.wm.save_as_mainfile(filepath=str(output), copy=True, check_existing=True)
    if "FINISHED" not in result:
        raise RuntimeError(f"Could not write {output}")


if __name__ == "__main__":
    if "--" in sys.argv:
        build(Path(sys.argv[sys.argv.index("--") + 1]).resolve())
    else:
        print(f"{len(glossary())} English and Vietnamese pairs checked against TA2.csv")
