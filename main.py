"""
Tukang Pelangi dari Pabrik Mati
A story entry for make.fun's Cerita Pendek Terbaik untuk Animasi AI: a full
short story of at most 1000 characters, concrete enough to be drawn shot by
shot, with characters who want something and an ending that lands.
No network, no randomness: every run writes the same story so both graded runs match byte for byte.
"""

from pathlib import Path

LINES = [
    "Setiap pukul empat pagi, Mbah Sari memanjat ke atap pabrik tekstil yang mati 20 tahun. Ia merakit pelangi: kaca botol pecah, kawat mesin, dan sisa pewarna biru.",
    "Bukan pelangi di langit. Pelangi kecil sebesar meja, digantung di halaman sekolah tempat cucunya, Rani, belajar.",
    "\u201cSupaya anak-anak tahu, yang rusak bisa menyala lagi,\u201d katanya.",
    "Suatu pagi pelangi itu gelap. Pewarna habis. Mbah Sari duduk di antara botol kosong, membelai kawat yang tak bicara.",
    "Rani pulang membawa payung kuningnya yang patah. Ingin melemparnya. Berhenti. Mengambilnya kembali. Naik ke atap.",
    "\u201cNek, kacanya pecah. Tapi kena matahari, masih tembus cahaya, kuning.\u201d",
    "Mereka merakit sampai senja. Dua tangan tua, dua tangan kecil. Pelangi baru itu menyala lebih hangat dari yang lama.",
    "Anak-anak berdesakan di halaman sekolah. Seorang bertanya, \u201cBu, boleh kami belajar jadi tukang pelangi?\u201d",
    "Mbah Sari tertawa untuk pertama kalinya sejak suaminya pergi. \u201cPabrik ini sudah mati, sayang. Tapi tukang pelangi tak pernah pensiun.\u201d",
]


def story_text() -> str:
    text = chr(10).join(LINES)
    assert len(text) <= 1000, f"story exceeds gate: {len(text)} chars"
    return text


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = story_text()
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
