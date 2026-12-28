# -*- coding: utf-8 -*-
"""Periksa naskah .docx: penanda yang masih tersisa, gambar, dan referensi.

Pakai:  python tools/cek-placeholder.py "Artikel-Case-06-PM25-Jakarta.docx"
Perlu:  pip install python-docx
"""
import re, sys, os

try:
    from docx import Document
except ImportError:
    sys.exit("python-docx belum terpasang. Jalankan: pip install python-docx")

PENANDA = {
    "ANGKA": re.compile(r"\[ANGKA[^\]]*\]"),
    "NILAI p": re.compile(r"\[NILAI p\]"),
    "ISI": re.compile(r"\[ISI:[^\]]*\]"),
    "NAMA": re.compile(r"\[NAMA[^\]]*\]"),
    "GAMBAR": re.compile(r"\[GAMBAR:[^\]]*\]"),
}
# Penanda yang memang diisi editor jurnal, bukan pekerjaan penulis.
MILIK_EDITOR = ("bulan tahun", "diisi editor")


def seluruh_teks(dok):
    bagian = [p.text for p in dok.paragraphs]
    for tabel in dok.tables:
        for baris in tabel.rows:
            for sel in baris.cells:
                bagian.append(sel.text)
    return "\n".join(bagian)


def periksa(path):
    dok = Document(path)
    teks = seluruh_teks(dok)
    print("=" * 64)
    print(os.path.basename(path))
    print("=" * 64)

    total_pr = 0
    for nama, pola in PENANDA.items():
        temuan = pola.findall(teks)
        milik_penulis = [t for t in temuan
                         if not any(k in t for k in MILIK_EDITOR)]
        total_pr += len(milik_penulis)
        catatan = ""
        if len(temuan) != len(milik_penulis):
            catatan = f"  ({len(temuan) - len(milik_penulis)} milik editor, tidak dihitung)"
        print(f"  {nama:8s}: {len(milik_penulis):4d}{catatan}")

    gambar = sum(1 for r in dok.part.rels.values() if "image" in r.reltype)
    caption = len(re.findall(r"^Figure \d+\.", teks, re.M))
    sisa_gambar = len(PENANDA["GAMBAR"].findall(teks))
    print(f"  Gambar tertanam: {gambar}, caption: {caption}", end="")
    if sisa_gambar:
        # Masih ada kotak [GAMBAR: ...] yang belum diisi, jadi selisih ini wajar.
        print(f"  ({sisa_gambar} kotak gambar belum diisi)")
        gambar_bermasalah = False
    elif gambar != caption:
        print("  <- jumlahnya beda padahal semua kotak sudah diisi, periksa penomoran")
        gambar_bermasalah = True
    else:
        print()
        gambar_bermasalah = False

    # Referensi: yang terdaftar tapi tidak dirujuk di badan teks
    paragraf = [p.text for p in dok.paragraphs]
    try:
        batas = next(i for i, p in enumerate(paragraf)
                     if p.strip().upper() == "REFERENCES")
    except StopIteration:
        batas = len(paragraf)
    badan = "\n".join(paragraf[:batas])
    daftar = [int(n) for n in re.findall(r"^\[(\d+)\]", teks, re.M)]
    dirujuk = {int(n) for n in re.findall(r"\[(\d+)\]", badan)}
    # Sitasi rentang, misal [15]-[17]: nomor di antaranya ikut terhitung dirujuk
    for a, b in re.findall(r"\[(\d+)\]\s*[-\u2013\u2014]\s*\[(\d+)\]", badan):
        dirujuk.update(range(int(a), int(b) + 1))
    belum = [n for n in daftar if n not in dirujuk]
    print(f"  Referensi terdaftar: {len(daftar)}")
    if belum:
        print(f"  Belum dirujuk di badan teks: {belum}  <- perbaiki sebelum submit")

    print()
    if total_pr == 0 and not belum and not gambar_bermasalah:
        print("  Bersih. Sisa pekerjaan tinggal baca ulang manual.")
    else:
        print(f"  Masih ada {total_pr} penanda milik penulis yang perlu diisi.")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for berkas in sys.argv[1:]:
        periksa(berkas)
