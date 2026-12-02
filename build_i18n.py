#!/usr/bin/env python3
"""Generate the English build of the portfolio from index.html.

Source of truth is index.html (Bahasa Melayu). Every visible string is mapped
here once, then en/index.html is written with lang="en", English head/meta,
a "BM" toggle and ../-relative asset paths.

Run after any copy change:  python3 build_i18n.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "index.html"
OUT_DIR = ROOT / "en"
OUT = OUT_DIR / "index.html"

DICT = {
    # topbar / nav
    "Isnin — Sabtu: 9 pagi — 9 malam": "Mon — Sat: 9am — 9pm",
    "Nak konsultasi? Klik untuk chat": "Want a consultation? Chat now",
    "Servis": "Services",
    "Harga": "Pricing",
    "Hubungi": "Contact",
    "Konsultasi Percuma": "Free Consultation",
    # hero
    "Portfolio Automasi AI": "AI Automation Portfolio",
    "Penyelesaian automasi AI yang bekerja untuk perniagaan anda —": "AI automation that works for your business —",
    ", walaupun anda tidur.": ", even while you sleep.",
    "Synergy Network Solution membina bot WhatsApp, ejen AI dan aliran kerja automatik yang mengambil tempahan, menjawab pelanggan, mengejar bayaran dan menyiapkan laporan — tanpa menunggu sesiapa bangun. Setiap sistem di bawah ini berjalan pada peranti sebenar, dipantau, dan ada pemiliknya.":
        "Synergy Network Solution builds WhatsApp bots, AI agents and automated workflows that take bookings, answer customers, chase payments and finish the reports — without waiting for anyone to wake up. Every system below runs on real hardware, is monitored, and has an owner.",
    "Minta demo hidup": "Request a live demo",
    "Tengok portfolio": "See the portfolio",
    "server MCP aktif": "active MCP servers",
    "servis berjalan 24/7": "services running 24/7",
    "industri dilayani": "industries served",
    "berat halaman ini": "page weight",
    # case section head
    "Kes automasi yang berjalan setiap hari": "Automation that runs every day",
    "Setiap kad di bawah ialah satu sistem yang benar-benar dijalankan: ada skrip, ada log, ada amaran apabila gagal. Bukan tangkapan skrin yang ditempah untuk kelihatan cantik.":
        "Every card below is a system actually in production: it has a script, a log, and an alert when it fails. Not a screenshot staged to look pretty.",
    # case 1
    "Hi, malam ni masih buka?": "Hi, are you open tonight?",
    "Buka sampai 11 malam. Nak saya bookingkan meja?": "Open till 11pm. Shall I book you a table?",
    "Nak, 4 orang.": "Yes, party of four.",
    "Siap. Meja 4 pax, 8:30 malam. Saya hantar pengesahan ✅": "Done. Table for 4, 8:30pm. Sending the confirmation ✅",
    "MejaDepan 24/7 Menjawab Waktu Pejabat Tutup": "MejaDepan 24/7 Answers After the Office Closes",
    "Pertanyaan luar waktu ditapis, ditempah, dan dimasukkan ke CRM — pemilik cuma nampak lead yang sudah panas.":
        "After-hours enquiries are qualified, booked and pushed into the CRM — the owner only sees leads that are already warm.",
    "Ejen AI": "AI agent",
    # case 2
    "Pertanyaan masuk": "Enquiry arrives",
    "Semak kekosongan": "Check availability",
    "Deposit + sahkan": "Deposit + confirm",
    "Booking Autopilot Homestay Yang Menutup Tempahan Sendiri": "A Homestay Booking Autopilot That Closes Its Own Bookings",
    "Tarikh, pax, kekosongan, sebut harga, pautan deposit dan peringatan — satu aliran, tanpa taip semula.":
        "Dates, pax, availability, quote, deposit link and reminders — one flow, nothing retyped.",
    "Tempahan": "Bookings",
    # case 3
    "Ulasan": "Reviews",
    "Balas": "Replied",
    "Review &amp; Reputasi Kafe Naik Tanpa Minta-Minta": "A Café's Reviews &amp; Reputation Grow Without Chasing",
    "QR di meja, satu ketikan untuk penilaian. Bintang 4–5 terus ke Google; 1–3 masuk WhatsApp pemilik dengan draf balasan.":
        "A QR on the table, one tap to rate. 4–5 stars go straight to Google; 1–3 land in the owner's WhatsApp with a drafted reply.",
    # case 4
    "Hai Aina, rawatan semalam macam mana? Kulit ok?": "Hi Aina, how was yesterday's treatment? Skin feeling okay?",
    "Ok sikit, tapi sikit kering.": "Better, but a little dry.",
    "Normal hari pertama. Saya hantar panduan jaga kulit ya. Slot semula 30 hari lagi nak?":
        "Normal on day one. I'll send the aftercare guide. Want your 30-day slot booked?",
    "Follow-Up Engine Yang Mengurangkan No-Show": "A Follow-Up Engine That Cuts No-Shows",
    "Tempahan masuk CRM, peringatan T-24j dan T-3j dihantar, slot yang dilepas diisi dari senarai menunggu.":
        "Bookings land in the CRM, T-24h and T-3h reminders go out, and dropped slots are refilled from the waitlist.",
    "Peringatan": "Reminders",
    # case 5
    "Lead iklan masuk": "Ad lead arrives",
    "Balas 90 saat": "Reply in 90 seconds",
    "Slot viewing": "Viewing slot",
    "Ejen Hartanah Balas Lead Dalam 90 Saat": "A Property Agent That Replies to Leads in 90 Seconds",
    "Lead dari iklan ditapis bajet dan pinjaman sebelum masuk kalendar viewing, kemudian drip 14 hari dalam BM/EN.":
        "Ad leads are screened for budget and financing before they hit the viewing calendar, then dripped for 14 days in BM/EN.",
    "Hartanah": "Real estate",
    # case 6
    "Jualan": "Sales",
    "Ringkasan Jualan Harian Sampai Sebelum Kedai Buka": "The Daily Sales Digest Lands Before the Shop Opens",
    "Eksport POS dibaca setiap pagi: jualan, item terlaris, margin, amaran stok rendah, dan draf pesanan pembekal.":
        "The POS export is read every morning: sales, top sellers, margin, low-stock alerts and a draft purchase order.",
    "Laporan": "Reporting",
    # case 7
    "Order saya bila sampai?": "When will my order arrive?",
    "Parcel SPX1234 dah bergerak, anggaran Khamis. Nak saya hantar tracking?": "Parcel SPX1234 is moving, ETA Thursday. Want the tracking link?",
    "Nak. Kalau nak return macam mana?": "Yes. And how do I return it?",
    "Dalam 7 hari, saya bagi pautan return + label. Senang.": "Within 7 days — I'll send the return link and label. Easy.",
    "Bot Order &amp; CS Untuk E-Dagang": "An Order &amp; CS Bot for E-commerce",
    "Status pesanan, ETA, pemulangan dan FAQ BM/EN. Kes rumit dieskalasi dengan konteks penuh, bukan \"sila tunggu\".":
        "Order status, ETA, returns and FAQs in BM/EN. Hard cases escalate with full context, not a \"please wait\".",
    "E-Dagang": "E-commerce",
    "Eskalasi": "Escalation",
    # case 8
    "Listing 01 — tajuk + deskripsi": "Listing 01 — title + copy",
    "Siap": "Done",
    "Reel 9:16 — 3 variasi": "Reel 9:16 — 3 variants",
    "Thumbnail 6 keping": "6 thumbnails",
    "Jadual posting": "Posting schedule",
    "7 hari": "7 days",
    "Kilang Kandungan: Satu Produk, Sepuluh Aset": "A Content Factory: One Product, Ten Assets",
    "Foto produk jadi salinan BM/EN, potongan iklan 9:16, thumbnail dan jadual posting — kelulusan melalui WhatsApp.":
        "Product photos become BM/EN copy, 9:16 ad cuts, thumbnails and a posting schedule — approved over WhatsApp.",
    "Kreatif": "Creative",
    # case 9
    "Foto kerosakan": "Damage photo",
    "Klasifikasi AI": "AI triage",
    "Kad kerja + ETA": "Job card + ETA",
    "Servis Teknikal: Foto Masuk, Kad Kerja Keluar": "Field Service: Photo In, Job Card Out",
    "Pelanggan hantar gambar, sistem kenal jenis kerja, kuot harga standard, jadualkan juruteknik dan ingatkan servis 6 bulan.":
        "The customer sends a photo, the system recognises the job type, quotes standard pricing, schedules a technician and sets a 6-month service reminder.",
    "Penjadualan": "Scheduling",
    # band
    "Suka portfolio ini? Kami bina satu ejen untuk perniagaan anda yang bekerja waktu anda tidur.":
        "Like this portfolio? We'll build one agent for your business that works while you sleep.",
    "Mulakan dengan audit RM350 — kami petakan aliran kerja anda, senaraikan tiga peluang automasi ikut pulangan, dan anggarkan jam yang dijimatkan sebulan. Audit dikreditkan jika anda terus mula.":
        "Start with a RM350 audit — we map your workflows, list three automation opportunities ranked by return, and estimate the hours saved each month. The audit is credited if you go ahead.",
    "Mula sekarang": "Start now",
    # services
    "Servis yang kami jalankan": "Services we run",
    "Dua belas disiplin, satu pasukan kecil. Yang penting bukan panjang senarai ini, tetapi mana satu yang benar-benar menyelesaikan masalah anda — kalau tiada yang sesuai, kami akan kata terus.":
        "Twelve disciplines, one small team. What matters isn't the length of this list but which one actually solves your problem — and if none fits, we'll say so plainly.",
    "Automasi AI": "AI Automation",
    "Ejen yang mengambil alih kerja berulang: menjawab pertanyaan, menyusun data, menghantar laporan. Berjalan 24 jam tanpa perlu ditunggu.":
        "Agents that take over repetitive work: answering enquiries, structuring data, sending reports. Running 24 hours a day without being watched.",
    "Tanya tentang ini →": "Ask about this →",
    "Pembangunan Perisian": "Software Development",
    "Sistem dalaman tersuai — tempahan, inventori, invois, keahlian — dibina ikut aliran kerja anda, bukan templat orang lain.":
        "Custom internal systems — bookings, inventory, invoicing, membership — built around your workflow, not someone else's template.",
    "Pembangunan Laman Web": "Web Development",
    "Laman ringan yang dimuat dalam satu saat, dioptimum untuk carian, dan mudah dikemas kini oleh staf anda sendiri.":
        "Lightweight sites that load in a second, are built for search, and are easy for your own staff to update.",
    "Penyelenggaraan Laman": "Website Maintenance",
    "Pemantauan uptime, kemas kini keselamatan, backup berjadual dan pembaikan pantas sebelum pelanggan perasan.":
        "Uptime monitoring, security updates, scheduled backups and fast fixes before customers notice.",
    "Pendaftaran domain, hosting, DNS, SSL dan e-mel perniagaan — dipasang, diuji, dan dipantau untuk anda.":
        "Domain registration, hosting, DNS, SSL and business email — installed, tested and monitored for you.",
    "Kempen carian pada kata kunci yang ada niat membeli, dengan penjejakan panggilan dan borang, laporan kos setiap petunjuk.":
        "Search campaigns on keywords with buying intent, with call and form tracking, and cost-per-lead reporting.",
    "Iklan Facebook dan Instagram: sasaran audiens, ujian kreatif, dan pengoptimuman belanjawan setiap minggu.":
        "Facebook and Instagram ads: audience targeting, creative testing and weekly budget optimisation.",
    "Video pendek yang menahan tontonan, disasarkan ikut minat dan lokasi, diukur ikut kos setiap pesanan.":
        "Short videos that hold attention, targeted by interest and location, measured on cost per order.",
    "Struktur laman, kandungan mengikut niat carian, schema dan pautan dalaman — disemak dan dikemas kini setiap bulan.":
        "Site structure, intent-led content, schema and internal links — reviewed and refreshed every month.",
    "Reka Bentuk UI/UX": "UI/UX Design",
    "Aliran pengguna, wireframe dan antara muka untuk laman serta aplikasi yang jelas digunakan pada skrin kecil.":
        "User flows, wireframes and interfaces for sites and apps that are clear to use on a small screen.",
    "Reka Grafik": "Graphic Design",
    "Identiti jenama, set templat media sosial dan bahan cetak yang kekal konsisten dengan nada perniagaan anda.":
        "Brand identity, social media template sets and print material that stay consistent with your brand voice.",
    "Video &amp; Animasi": "Video &amp; Animation",
    "Video promosi pendek, animasi penerangan dan sari kata automatik untuk TikTok, Reels dan YouTube.":
        "Short promo videos, explainer animation and automatic captions for TikTok, Reels and YouTube.",
    "Juga tersedia:": "Also available:",
    "e-mel sejuk": "cold email",
    "pengurusan media sosial": "social media management",
    "Tanya kemampuan kami →": "Ask what we can cover →",
    # pricing
    "Harga permulaan": "Starting prices",
    "Sebut harga tepat selepas audit. Skop ditulis, deposit 50%, tiada caj tersembunyi.":
        "Exact quotes come after the audit. Scope in writing, 50% deposit, no hidden charges.",
    "Audit Automasi": "Automation Audit",
    "Satu sesi 60 minit, satu laporan: peta aliran kerja, 3 peluang automasi, anggaran jam dijimatkan. Dikreditkan jika terus mula.":
        "One 60-minute session, one report: workflow map, 3 automation opportunities, estimated hours saved. Credited if you start right after.",
    "Mula dengan audit →": "Start with the audit →",
    "Automasi Tunggal": "Single Automation",
    "dari RM 1,200": "from RM 1,200",
    "Satu aliran penuh, skrip dan penjadualan, log serta amaran Telegram, dokumentasi dan 14 hari sokongan. Retainer RM150–250/bulan.":
        "One complete flow, scripts and scheduling, logs with Telegram alerts, documentation and 14 days of support. Retainer RM150–250/month.",
    "Tanya butiran →": "Ask for details →",
    "Sistem Penuh": "Full System",
    "dari RM 3,500": "from RM 3,500",
    "Berbilang aliran, dashboard, backup berjadual dan hardening, integrasi AI atau bot, dokumentasi dan 30 hari sokongan.":
        "Multiple flows, a dashboard, scheduled backups and hardening, AI or bot integration, documentation and 30 days of support.",
    "Bincang skop →": "Discuss scope →",
    # contact
    "Mula dengan konsultasi percuma": "Start with a free consultation",
    "Beritahu aliran kerja yang paling banyak makan masa. Kami balas dalam 24 jam dengan strategi ringkas untuk perniagaan anda.":
        "Tell us which workflow eats the most time. We reply within 24 hours with a short strategy for your business.",
    "Respons paling laju. Hantar contoh perbualan atau tangkapan skrin proses anda.":
        "Fastest response. Send a sample conversation or a screenshot of your process.",
    "Isnin — Sabtu: 9 pagi — 9 malam. Untuk perbincangan skop yang lebih panjang.":
        "Mon — Sat: 9am — 9pm. For longer scope discussions.",
    "Hantar Brief": "Send a Brief",
    "Senaraikan tiga proses paling menyusahkan. Kami balas dengan cadangan dan anggaran kos.":
        "List the three most painful processes. We reply with a proposal and a cost estimate.",
    "Hantar melalui WhatsApp": "Send via WhatsApp",
    # footer
    "Automasi AI, bot WhatsApp dan sistem dalaman untuk perniagaan kecil dan sederhana di Malaysia. Dibina ringan, dijalankan 24/7.":
        "AI automation, WhatsApp bots and internal systems for small and mid-sized businesses in Malaysia. Built light, run 24/7.",
    "Syarikat": "Company",
    "Penyelesaian": "Solutions",
    "Bot WhatsApp": "WhatsApp Bot",
    "Automasi Laporan": "Report Automation",
    "Laman &amp; Dashboard": "Sites &amp; Dashboards",
    "Panggilan": "Call us",
    "Synergy Network Solution. Hak cipta terpelihara.": "Synergy Network Solution. All rights reserved.",
    "Waktu Malaysia (GMT+8) · Balasan dalam 24 jam": "Malaysia time (GMT+8) · Replies within 24 hours",
}

HEAD_REPL = [
    ('<html lang="ms">', '<html lang="en">'),
    ("<title>Synergy Network Solution — Portfolio Automasi AI</title>",
     "<title>Synergy Network Solution — AI Automation Portfolio</title>"),
    ('content="Portfolio automasi AI Synergy Network Solution: bot WhatsApp, ejen AI, dan aliran kerja yang berjalan 24/7 untuk beauty, F&B, e-dagang, homestay, pendidikan dan hartanah di Malaysia."',
     'content="AI automation portfolio for Synergy Network Solution: WhatsApp bots, AI agents and workflows running 24/7 for beauty, F&B, e-commerce, homestay, education and real estate in Malaysia."'),
    ('<link rel="canonical" href="https://hafizi97.github.io/portfolio/">',
     '<link rel="canonical" href="https://hafizi97.github.io/portfolio/en/">'),
    ('<meta property="og:locale" content="ms_MY">', '<meta property="og:locale" content="en_MY">'),
    ('<meta property="og:url" content="https://hafizi97.github.io/portfolio/">',
     '<meta property="og:url" content="https://hafizi97.github.io/portfolio/en/">'),
    ('<meta property="og:title" content="Synergy Network Solution — Portfolio Automasi AI">',
     '<meta property="og:title" content="Synergy Network Solution — AI Automation Portfolio">'),
    ('<meta property="og:description" content="Bot WhatsApp, ejen AI dan aliran kerja yang berjalan 24/7 — dibina, diuji dan dipantau, bukan sekadar demo.">',
     '<meta property="og:description" content="WhatsApp bots, AI agents and workflows running 24/7 — built, tested and monitored, not just a demo.">'),
    ('<meta property="og:image:alt" content="Synergy Network Solution — portfolio automasi AI">',
     '<meta property="og:image:alt" content="Synergy Network Solution — AI automation portfolio">'),
    ('<meta name="twitter:title" content="Synergy Network Solution — Portfolio Automasi AI">',
     '<meta name="twitter:title" content="Synergy Network Solution — AI Automation Portfolio">'),
    ('<meta name="twitter:description" content="Bot WhatsApp, ejen AI dan aliran kerja yang berjalan 24/7.">',
     '<meta name="twitter:description" content="WhatsApp bots, AI agents and workflows running 24/7.">'),
    ('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="../style.css">'),
    # JSON-LD
    ('"description": "Automasi AI, bot WhatsApp dan ejen pintar untuk perniagaan kecil dan sederhana di Malaysia.",',
     '"description": "AI automation, WhatsApp bots and intelligent agents for small and mid-sized businesses in Malaysia.",'),
    ('"name": "Audit Automasi"', '"name": "Automation Audit"'),
    ('"name": "Automasi Tunggal"', '"name": "Single Automation"'),
    ('"name": "Sistem Penuh"', '"name": "Full System"'),
    ('"Automasi AI", "Pembangunan perisian", "Pembangunan laman web", "Penyelenggaraan laman web",',
     '"AI automation", "Software development", "Web development", "Website maintenance",'),
    ('"Domain dan hosting", "Google Ads", "Meta Ads", "TikTok Ads", "SEO",',
     '"Domain and hosting", "Google Ads", "Meta Ads", "TikTok Ads", "SEO",'),
    ('"Reka bentuk UI/UX", "Reka grafik", "Video dan animasi", "Bot WhatsApp", "Ejen AI"',
     '"UI/UX design", "Graphic design", "Video and animation", "WhatsApp bots", "AI agents"'),
    # language toggle: BM -> EN is current
    ('<a class="lang" href="en/" hreflang="en" lang="en" aria-label="Switch to English"><b>BM</b><i>|</i><span>EN</span></a>',
     '<a class="lang" href="../" hreflang="ms" lang="ms" aria-label="Tukar ke Bahasa Melayu"><span>BM</span><i>|</i><b>EN</b></a>'),
]

MALAY = re.compile(r"\b(dan|yang|untuk|dengan|anda|kami|atau|tidak|dalam|ini|itu|bila|sudah|boleh|kepada|dari|pada|juga|lebih|setiap|saya|anda|ialah|akan|telah|dah|tak|sini|sana)\b", re.I)


def translate(html: str) -> str:
    parts = re.split(r"(<[^>]+>)", html)
    out, raw = [], False
    for part in parts:
        if part.startswith("<"):
            low = part.lower()
            if low.startswith("<script") or low.startswith("<style"):
                raw = True
            elif low.startswith("</script") or low.startswith("</style"):
                raw = False
            out.append(part)
            continue
        if raw:
            out.append(part)
            continue
        core = " ".join(part.split())
        if core and core in DICT:
            lead = part[: len(part) - len(part.lstrip())]
            trail = part[len(part.rstrip()):]
            out.append(lead + DICT[core] + trail)
        else:
            out.append(part)
    return "".join(out)


def untranslated(html: str) -> list:
    body = html[html.index("<body>"):]
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S)
    bad = []
    for part in re.split(r"(<[^>]+>)", body):
        if part.startswith("<"):
            continue
        core = " ".join(part.split())
        if core and MALAY.search(core) and core not in DICT:
            bad.append(core)
    return list(dict.fromkeys(bad))


def main() -> int:
    html = SRC.read_text(encoding="utf-8")
    en = translate(html)
    for old, new in HEAD_REPL:
        if old not in en:
            print(f"WARN head replacement not found: {old[:70]}", file=sys.stderr)
        en = en.replace(old, new, 1)

    OUT_DIR.mkdir(exist_ok=True)
    OUT.write_text(en, encoding="utf-8")

    left = untranslated(en)
    print(f"wrote {OUT.relative_to(ROOT)}  ({len(en):,} chars)")
    print(f"dictionary entries: {len(DICT)}   untranslated segments: {len(left)}")
    for s in left:
        print("  LEFT:", s[:120])
    return 0 if not left else 1


if __name__ == "__main__":
    raise SystemExit(main())
