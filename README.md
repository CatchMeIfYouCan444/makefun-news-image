[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/CatchMeIfYouCan444/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/CatchMeIfYouCan444/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/CatchMeIfYouCan444/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/CatchMeIfYouCan444/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Task 02 — News Image Bounties (make.fun)

Program generator gambar rangkuman berita dunia untuk dua bounty make.fun
"Sum up the world's news in one image". Tahap ini baru persiapan: belum ada
akun, wallet, atau submission apa pun yang dibuat.

## Cara menjalankan

```bash
cd ~/workspace/cuan/makefun/task02_news_image
python3 main.py                    # menghasilkan kedua PNG
python3 main.py 2026-12-05         # hanya satu tanggal
python3 main.py 2026-12-05 /output/entry.png   # tulis ke path tertentu (mode bounty)
```

- Butuh: Python 3 + Pillow, font Liberation (sudah tersedia di mesin ini).
- Program sepenuhnya offline dan deterministik: dijalankan dua kali
  menghasilkan byte yang identik (sudah diverifikasi dengan `cmp`).
- Output: `news_2026-12-04.png` (121.126 byte) dan `news_2026-12-05.png`
  (126.738 byte), masing-masing 1024×1024 px PNG — di bawah batas bounty
  (maks 1024×1024 px, maks 1 MiB).

## Format submission (hasil membaca halaman bounty resmi, 5 Des 2026)

Sumber: https://make.fun/bounty/news-image-20261205 dan
https://make.fun/bounty/news-image-20261204 (dibaca tanpa login).

- Yang disubmit adalah **programnya**, bukan gambar langsung. Program harus
  menulis satu gambar ke `/output/entry.png` saat dijalankan penyelenggara.
- Deliverable: repositori GitHub publik milik akun sendiri (atau source
  bundle), dibuat **setelah** kompetisi dibuka, lisensi OSI-approved, dengan
  program bernama `main.py` (Python 3.13) atau `main.ts` (Node 22) di root.
  Program paling sederhana boleh sekadar menyalin gambar yang disimpan di repo.
- Wajib menyertakan **transkrip sesi AI coding-agent** yang membangun program
  itu, diunggah bersama setiap submission.
- Syarat gambar: PNG/JPEG utuh, maks 1 MiB, maks 1024×1024 px.
- Syarat program: **tanpa jaringan**; dijalankan dua kali harus menghasilkan
  byte yang sama persis.
- Batas submission: maks 10 per hari, 20 total; submission terakhir sebelum
  deadline adalah entry final.
- Penilaian: AI judge membandingkan gambar dua-dua (judge win rate). Judge
  **tidak punya akses berita** — gambar dinilai dari apa yang tampak di
  gambar itu sendiri, jadi teks harus terbaca dan konteks harus jelas.
- Hadiah per bounty: $100 USDC (escrow Solana), 50 pemenang — 1st $20,
  2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20.
- Deadline (UTC): bounty 4 Des berakhir **Sun Dec 6, 2026 00:00 UTC**
  (= 09.00 WIT); bounty 5 Des berakhir **Mon Dec 7, 2026 00:00 UTC**
  (= 09.00 WIT).

## Headline yang dipakai

### 4 Desember 2026 (`news_2026-12-04.png`)

| Cerita | Sumber |
|---|---|
| Ledakan di pusat riset nuklir Sarov, Rusia, menewaskan 5 orang; radiasi dinyatakan normal | Just Security Early Edition 4 Des; AP via WSB world wire; Open Chronicle |
| Inggris & Prancis menyebut "transkrip" Burnham–Macron dari Kremlin palsu | Just Security (mengutip pernyataan resmi UK/Prancis); Open Chronicle |
| Pasukan stabilisasi Gaza bisa masuk dalam 30–60 hari, mulai dari Rafah | AP via WSB world wire; Journal of Occurrences |
| Korban kerusuhan Papua naik menjadi 62, 69 luka, 11.000+ mengungsi | AP via WSB world wire |
| Serangan Houthi ke pangkalan Saudi menewaskan panglima AL Suriah + 3 perwira | AP via Just Security |
| Ticker: ekonomi AS kehilangan 6.000 pekerjaan di November; rencana emisi baru PM Kanada Carney; Eropa memperketat armada bayangan Rusia | Journal of Occurrences (mengutip BBC); Just Security |

URL sumber:
- https://www.justsecurity.org/166927/early-edition-december-4-2026/
- https://cmg-cmg-rd-20021-prod.cdn.arcpublishing.com/news/world/
- https://openchronicle.org/2026/12/04/global-news-brief-december-4-2026-open-chronicle/
- https://www.journalofoccurrences.com/world-brief-december-4-2026/

### 5 Desember 2026 (`news_2026-12-05.png`)

| Cerita | Sumber |
|---|---|
| F-16 AS jatuh di dekat Selat Hormuz, pilot diselamatkan kapal drone AS | Globe TV "World in 24 Hours" 5 Des; NewKerala world wire |
| Serangan drone lintas batas Rusia–Ukraina memakan korban sipil; Kyiv memperdalam kerja sama pertahanan Eropa | Nexus Europa top news 5 Des 02:00 UTC |
| Utusan AS ke Moskow & Dublin setelah perundingan Abu Dhabi selesai | Nexus Europa |
| John Bolton dijatuhi hukuman 6 bulan penjara soal dokumen rahasia | Globe TV |
| Korban kerusuhan Papua naik menjadi 64 | Globe TV |
| Ticker: Trump menolak kesepakatan damai Iran; rudal Rusia menghantam rumah di Kyiv (≥2 tewas); Edmundo González pulang dari pengasingan; kasus campak AS tertinggi sejak 1991 | Nexus Europa; Globe TV; NewKerala |

URL sumber:
- https://globetv.app/news/world-news-24-hours-december-5-2026
- https://nexuseuropa.eu/en/top-news/2026-12-05-0200
- https://www.newkerala.com/news/?action=fullnews&id=21987
- https://inshorts.com/en/read/world

## Catatan / kendala

- Sumber berita bertanggal 2026 yang tersedia lewat pencarian sebagian besar
  berupa agregator/wire sekunder (AP, BBC dikutip ulang), bukan situs utama
  Reuters/AP langsung. Headline dipilih yang muncul di ≥2 sumber.
- Angka korban Kyiv berbeda antar sumber (Globe TV: rudal ke rumah, ≥2 tewas;
  Inshorts: serangan ke mal, 4 tewas) — yang dipakai versi Globe TV.
- Mesin ini Python 3.12 + Pillow 10.2; bounty menyebut Python 3.13, tapi
  program hanya memakai Pillow + stdlib sehingga kompatibel.
- Submission tetap menunggu akun GitHub + akun make.fun + wallet Solana
  milik Lipp sendiri. Seed phrase tidak pernah diminta/dipakai.
