"""Pembaca .xlsx sederhana (hanya nilai sel), tanpa paket tambahan."""
import re
import zipfile
from xml.etree import ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _column_index(ref: str) -> int:
    index = 0
    for char in re.match(r"[A-Z]+", ref).group(0):
        index = index * 26 + ord(char) - ord("A") + 1
    return index - 1


def _text(element) -> str:
    # gabungkan potongan teks, abaikan petunjuk baca (rPh)
    parts = [t.text or "" for t in element.findall(f"{NS}t")]
    parts += [t.text or "" for t in element.findall(f"{NS}r/{NS}t")]
    return "".join(parts)


def _number(value: str) -> str:
    """Angka ditulis tanpa '.0' atau notasi ilmiah."""
    number = float(value)
    if number.is_integer():
        return str(int(number))
    return value


class Workbook:
    def __init__(self, path):
        self.zip = zipfile.ZipFile(path)

        self.shared = []
        if "xl/sharedStrings.xml" in self.zip.namelist():
            root = ET.fromstring(self.zip.read("xl/sharedStrings.xml"))
            self.shared = [_text(item) for item in root.findall(f"{NS}si")]

        rels = ET.fromstring(self.zip.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels}

        book = ET.fromstring(self.zip.read("xl/workbook.xml"))
        self.sheets = {}
        for sheet in book.iter(f"{NS}sheet"):
            target = targets[sheet.get(f"{REL_NS}id")].lstrip("/").removeprefix("xl/")
            self.sheets[sheet.get("name")] = f"xl/{target}"

    def rows(self, name):
        """Menghasilkan setiap baris sebagai dict {indeks_kolom: teks}."""
        with self.zip.open(self.sheets[name]) as stream:
            for _, element in ET.iterparse(stream):
                if element.tag != f"{NS}row":
                    continue

                row = {}
                for cell in element.findall(f"{NS}c"):
                    kind = cell.get("t")
                    if kind == "inlineStr":
                        value = _text(cell.find(f"{NS}is"))
                    else:
                        raw = cell.findtext(f"{NS}v")
                        if raw is None:
                            continue
                        if kind == "s":
                            value = self.shared[int(raw)]
                        elif kind in ("str", "e", "b"):
                            value = raw
                        else:
                            value = _number(raw)

                    value = value.strip()
                    if value:
                        row[_column_index(cell.get("r"))] = value

                yield row
                element.clear()
