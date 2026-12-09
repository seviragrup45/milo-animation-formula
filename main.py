#!/usr/bin/env python3
"""Formula Animasi Milo — menulis teks formula ke /output/entry.txt.

Deterministik, tanpa jaringan, tanpa acak: setiap kali dijalankan hasilnya
sama. Teks formula ditulis dalam Bahasa Indonesia, tanpa musik.
"""
import os

FORMULA = (
    "FORMULA MILO \u2014 KUNCI KARAKTER: Milo, kucing oranye, badan sedang, garis tipis, mata hijau bulat, "
    "hidung merah muda, ekor panjang ujung putih, kalung lonceng kecil. Lentera: kertas bundar, cahaya kuning "
    "hangat, gagang bambu. Ulang kalimat ini kata demi kata di tiap adegan. SUARA: tanpa musik; hujan rintik "
    "sedang, langkah basah, dengkur pelan, dengung lentera rendah, guntur jauh; suara kucing hanya meong pelan "
    "(adegan 2) dan dengkur (adegan 4), tanpa dialog. ADEGAN: 1) jalan hujan, Milo berteduh; 2) menemukan "
    "lentera; 3) lentera menyala; 4) pulang di bawah hujan. TIAP ADEGAN, prompt = [kunci karakter] + [aksi] + "
    "[hujan] + [cahaya lentera] + [kamera]. ALAT: generator video AI; 16:9; 24fps; seed tetap 7; 5 detik per "
    "adegan; potong langsung; warna hangat; cahaya lembut; pantulan lentera di genangan; kamera diam lalu mendekat pelan. CEK AKHIR: karakter, "
    "cahaya, dan suara sama di semua adegan."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula harus 1-1000 karakter, dapat {len(text)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
