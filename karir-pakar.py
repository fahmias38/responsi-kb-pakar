import streamlit as st

data_karir = {
    "Frontend Developer": ["kreatif_visual", "tampilan_menarik", "produk_langsung_pakai", "tim_besar"],
    "Backend Developer": ["akar_masalah", "rapi_efisien", "logika_kompleks", "fokus_lama"],
    "Mobile Developer": ["produk_langsung_pakai", "coba_hal_baru", "deadline_cepat", "kreatif_visual"],
    "UI/UX Designer": ["tampilan_menarik", "kreatif_visual", "suka_interaksi", "bosan_monoton"],
    "Data Analyst": ["pola_data", "ketelitian_tinggi", "teliti_detail", "strategi"],
    "AI / ML Engineer": ["logika_kompleks", "eksperimen", "pola_data", "fokus_lama"],
    "Cybersecurity Analyst": ["tantangan_keamanan", "akar_masalah", "strategi", "teliti_detail"],
    "QA / Software Tester": ["ketelitian_tinggi", "teliti_detail", "akar_masalah", "nyaman_sendiri"],
    "Game Developer": ["kreatif_visual", "logika_kompleks", "coba_hal_baru", "eksperimen"],
    "Cloud / DevOps Engineer": ["sistem_stabil", "rapi_efisien", "akar_masalah", "fokus_lama"],
}

detail_karir = {
    "Frontend Developer": {
        "penjelasan": "Kamu punya sense visual yang bagus dan suka lihat hasil kerja langsung dipakai banyak orang. Bikin tampilan yang keren sekaligus nyaman dipakai itu cocok banget buat kamu.",
        "skill": "HTML / CSS / JavaScript, React atau Vue, State Management, Responsiveness & Accessibility",
        "roadmap": "Kuasai dasar web dulu, lalu pilih framework modern seperti React atau Vue. Setelah itu bikin portfolio project yang tampilannya menarik.",
    },

    "Backend Developer": {
        "penjelasan": "Kamu lebih suka kerja di balik layar. Ngatur logika sistem, bikin alur yang rapi, dan nyari akar masalah itu justru bikin puas.",
        "skill": "Python / Node.js / Java, SQL & NoSQL, REST API Design, System Architecture",
        "roadmap": "Mulai dari satu bahasa backend, pahami database dan API, lalu lanjut ke arsitektur sistem dan keamanan.",
    },

    "Mobile Developer": {
        "penjelasan": "Kamu suka bikin sesuatu yang langsung ada di genggaman orang. Dunia mobile yang cepat berubah dan penuh tantangan cocok buat tipe kamu.",
        "skill": "Flutter / React Native, Kotlin atau Swift, API Integration, UX Mobile Principles",
        "roadmap": "Pilih jalur native atau cross-platform, pelajari UI mobile, integrasi API, lalu coba publish aplikasi ke store.",
    },

    "UI/UX Designer": {
        "penjelasan": "Kamu cenderung mikirin kenyamanan pengguna dan tampilan yang enak dilihat. Kamu cocok bikin produk yang simpel, estetik, dan gampang dipakai.",
        "skill": "Figma, Wireframing & Prototyping, User Research, Design System",
        "roadmap": "Pelajari dasar desain dan user experience, kuasai Figma, bikin prototype, lalu bangun case study portfolio.",
    },

    "Data Analyst": {
        "penjelasan": "Kalau orang lain lihat angka doang, kamu bisa lihat pola dan maknanya. Kamu cocok jadi orang yang bantu ambil keputusan lewat data.",
        "skill": "SQL, Python (Pandas), Tableau / Power BI, Statistika Dasar",
        "roadmap": "Mulai dari Excel dan SQL, lanjut ke visualisasi data, pahami statistik dasar, lalu bikin dashboard portfolio.",
    },

    "AI / ML Engineer": {
        "penjelasan": "Kamu suka tantangan rumit, senang eksperimen, dan penasaran gimana mesin bisa 'belajar'. Dunia AI cocok banget buat rasa ingin tahu kamu.",
        "skill": "Python, TensorFlow / PyTorch, Scikit-learn, Matematika & Statistika",
        "roadmap": "Kuasai Python dan matematika dasar, pahami machine learning, lanjut ke deep learning, lalu coba deploy model.",
    },

    "Cybersecurity Analyst": {
        "penjelasan": "Kamu suka mikir celah dari suatu sistem dan tertarik soal keamanan. Rasa penasaran dan ketelitianmu cocok banget di bidang ini.",
        "skill": "Networking, Linux, Penetration Testing, Risk Analysis & Security Tools",
        "roadmap": "Pelajari jaringan dan Linux, pahami dasar keamanan siber, coba tools testing, lalu lanjut ke sertifikasi.",
    },

    "QA / Software Tester": {
        "penjelasan": "Kamu teliti dan sering sadar hal kecil yang orang lain lewatkan. Cocok banget jadi penjaga kualitas produk sebelum dipakai user.",
        "skill": "Manual Testing, Selenium / Cypress, Test Case Design, Bug Tracking",
        "roadmap": "Mulai dari testing manual, belajar bikin test case, lanjut automation testing, lalu pahami CI/CD.",
    },

    "Game Developer": {
        "penjelasan": "Kamu suka gabungan kreativitas dan logika. Bikin dunia game dari nol dan ngasih pengalaman seru ke pemain bakal cocok buat kamu.",
        "skill": "C# / C++, Unity / Unreal Engine, Game Physics, 2D & 3D Math",
        "roadmap": "Pilih engine seperti Unity atau Unreal, pelajari bahasanya, bikin game kecil dulu, lalu naik ke project lebih kompleks.",
    },

    "Cloud / DevOps Engineer": {
        "penjelasan": "Kamu suka sistem yang stabil, rapi, dan jalan mulus tanpa drama. Ngurus server, deployment, dan infrastruktur cocok buat tipe kamu.",
        "skill": "Linux, Docker, Kubernetes, AWS / GCP, CI/CD & Scripting",
        "roadmap": "Mulai dari Linux dan scripting, pahami networking, lanjut ke Docker dan Kubernetes, lalu belajar cloud platform.",
    },
}

semua_pertanyaan = [
    ("teliti_detail", "Kalau ada detail kecil yang janggal atau terlewat, kamu biasanya cepat sadar nggak?"),
    ("nyaman_sendiri", "Kamu nyaman nggak kalau harus kerja sendiri dalam waktu lama sambil fokus penuh?"),
    ("suka_interaksi", "Kamu lebih semangat kalau bisa diskusi dan tukar ide bareng banyak orang nggak?"),
    ("coba_hal_baru", "Kalau ada hal baru yang menantang, kamu biasanya tertarik buat nyobain nggak?"),
    ("kreatif_visual", "Kamu cukup peduli sama tampilan, warna, dan hal-hal visual yang enak dilihat nggak?"),
    ("akar_masalah", "Kalau ada error atau masalah, kamu suka penasaran nyari penyebab utamanya nggak?"),
    ("pola_data", "Ngeliat data terus nemuin pola atau insight dari situ terasa seru buat kamu nggak?"),
    ("rapi_efisien", "Kamu suka nggak kalau sesuatu bisa dibuat lebih rapi, simpel, dan efisien?"),
    ("strategi", "Sebelum mulai sesuatu, kamu biasanya mikir strategi dulu nggak?"),
    ("logika_kompleks", "Masalah yang rumit dan butuh mikir mendalam justru menarik buat kamu nggak?"),
    ("tampilan_menarik", "Kalau bikin aplikasi atau proyek, kamu lebih tertarik ngurus tampilannya nggak?"),
    ("ketelitian_tinggi", "Pekerjaan yang butuh ketelitian tinggi sampai detail kecil cocok buat kamu nggak?"),
    ("tantangan_keamanan", "Hal-hal tentang keamanan data, privasi, atau proteksi sistem bikin kamu tertarik nggak?"),
    ("produk_langsung_pakai", "Kamu senang nggak bikin sesuatu yang bisa langsung dipakai orang banyak?"),
    ("sistem_stabil", "Menurut kamu, sistem yang stabil lebih penting daripada banyak fitur baru nggak?"),
    ("fokus_lama", "Kalau lagi ngerjain masalah menarik, kamu bisa betah fokus berjam-jam nggak?"),
    ("bosan_monoton", "Kamu cepat bosan nggak kalau kerjaannya itu-itu aja dan monoton?"),
    ("deadline_cepat", "Kamu lebih semangat kalau kerja di situasi cepat dengan deadline ketat nggak?"),
    ("tim_besar", "Kerja bareng tim besar dan sering koordinasi nyaman buat kamu nggak?"),
    ("eksperimen", "Kalau belum tahu hasilnya, kamu tetap berani coba-coba cara baru nggak?")
]


st.set_page_config(
    page_title="PathFinder - Pakar Karir IT",
    page_icon="P",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Syne:wght@700;800&display=swap');

html, body, [class*="css"], .stApp {
    background-color: #05080f !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #e8eaf0;
}
h1, h2, h3, h4 {
    font-family: 'Syne', sans-serif !important;
    color: #e8eaf0 !important;
}
.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(0,210,255,0.07) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(255,220,50,0.05) 0%, transparent 60%);
    pointer-events: none;
    z-index: 0;
}
#MainMenu, header[data-testid="stHeader"], footer { display: none !important; }
.stDeployButton { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }

.stProgress > div > div {
    background: linear-gradient(90deg, #00d2ff, #ffdc32) !important;
    border-radius: 99px;
    box-shadow: 0 0 10px rgba(0,210,255,0.4);
}
.stProgress > div {
    background: rgba(255,255,255,0.06) !important;
    border-radius: 99px;
}

/* ── BUTTON STYLE (Dark Theme Base) ── */
.stButton > button {
    align-items: center;
    appearance: none;
    background-color: rgba(255, 255, 255, 0.05) !important;
    border-radius: 24px !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: none !important;
    box-sizing: border-box;
    color: #e8eaf0 !important;
    cursor: pointer;
    display: inline-flex;
    fill: currentcolor;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    height: 48px !important;
    justify-content: center;
    letter-spacing: .25px;
    line-height: normal;
    max-width: 100%;
    overflow: visible;
    padding: 2px 24px !important;
    position: relative;
    text-align: center;
    text-transform: none;
    transition: all 0.2s ease !important;
    user-select: none;
    -webkit-user-select: none;
    touch-action: manipulation;
    width: 100% !important;
    will-change: transform,opacity;
    z-index: 0;
}
.stButton > button:hover {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(0, 210, 255, 0.4) !important;
    color: #fff !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
    outline: none;
}
.stButton > button:focus {
    outline: none;
}

/* ── PRIMARY BUTTON (Selected / Main Action) ── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #00d2ff, #0099cc) !important;
    color: #05080f !important;
    border: none !important;
    box-shadow: 0 0 15px rgba(0, 210, 255, 0.4) !important;
}
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #00b8e6, #0088b3) !important;
    box-shadow: 0 0 20px rgba(0, 210, 255, 0.6) !important;
    color: #05080f !important;
}

.page-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2rem, 5vw, 3.5rem);
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 0%, #00d2ff 50%, #ffdc32 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.1;
    margin-bottom: 24px;
}
.page-sub {
    font-size: 1.05rem;
    color: #6878a0 !important;
    line-height: 1.6;
    margin-bottom: 32px;
}
.counter-pill {
    display: inline-block;
    background: rgba(0,210,255,0.1);
    border: 1px solid rgba(0,210,255,0.25);
    color: #00d2ff !important;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 99px;
    margin-bottom: 16px;
}
.welcome-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 32px 36px;
    margin: 40px 0 48px;
    font-size: 0.95rem;
    color: #8090a8 !important;
    line-height: 1.7;
}
.question-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.04) 0%, rgba(255,255,255,0.02) 100%);
    border: 1px solid rgba(0,210,255,0.15);
    border-radius: 20px;
    padding: 3rem 2.5rem;
    margin: 1.5rem 0;
    text-align: center;
    box-shadow: 0 8px 40px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.05);
    position: relative;
    overflow: hidden;
}
.question-card::before {
    content: '';
    position: absolute;
    top: -40px; left: -40px;
    width: 150px; height: 150px;
    background: radial-gradient(circle, rgba(0,210,255,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.question-text {
    font-size: clamp(1.1rem, 2.5vw, 1.4rem);
    font-weight: 500;
    color: #e8eaf0;
    line-height: 1.65;
    margin: 0;
}
.toggle-label {
    text-align: center;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #334a70 !important;
    margin-bottom: 10px;
}

/* leaderboard */
.lb-item {
    display: flex;
    align-items: center;
    gap: 24px;
    padding: 22px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.lb-item:last-child { border-bottom: none; }
.lb-rank {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    min-width: 72px;
    text-align: center;
    line-height: 1;
}
.lb-rank-1 { color: #ffd700; }
.lb-rank-2 { color: #a0b4cc; }
.lb-rank-3 { color: #cd7f32; }
.lb-info { flex: 1; }
.lb-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #e8eaf0 !important;
}
.lb-pct {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    line-height: 1;
    text-align: right;
}
.lb-pct-1 { color: #ffd700; }
.lb-pct-2 { color: #00d2ff; }
.lb-pct-3 { color: #cd7f32; }
.lb-pct-label { font-size: 0.72rem; color: #334a70 !important; margin-top: 2px; text-align: right; }

.section-divider {
    display: flex; align-items: center; gap: 16px; margin: 40px 0 20px;
}
.section-divider-line {
    flex: 1; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent);
}
.section-divider-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem; font-weight: 700;
    letter-spacing: 0.16em; text-transform: uppercase;
    color: #334a70 !important; white-space: nowrap;
}

/* detail cards — hover ON */
.detail-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px;
    padding: 28px 24px;
    position: relative;
    overflow: hidden;
    transition: all 0.4s ease;
    cursor: default;
}
.detail-card:hover {
    background: rgba(255,255,255,0.055);
    border-color: rgba(0,210,255,0.3);
    transform: translateY(-6px);
    box-shadow: 0 20px 50px rgba(0,0,0,0.5), 0 0 40px rgba(0,210,255,0.07);
}
.detail-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, transparent, rgba(0,210,255,0.5), transparent);
    opacity: 0;
    transition: opacity 0.4s ease;
}
.detail-card:hover::before { opacity: 1; }

.detail-rank-badge {
    display: inline-flex; align-items: center;
    border-radius: 99px; padding: 4px 12px;
    font-size: 0.75rem; font-weight: 700;
    letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 14px;
}
.badge-1 { color: #ffd700 !important; border: 1px solid rgba(255,215,0,0.3); background: rgba(255,215,0,0.07); }
.badge-2 { color: #00d2ff !important; border: 1px solid rgba(0,210,255,0.3); background: rgba(0,210,255,0.07); }
.badge-3 { color: #cd7f32 !important; border: 1px solid rgba(205,127,50,0.3); background: rgba(205,127,50,0.07); }

.detail-name {
    font-family: 'Syne', sans-serif; font-size: 1.3rem; font-weight: 700;
    color: #e8eaf0 !important; margin-bottom: 16px;
}
.detail-desc { font-size: 0.92rem; color: #8090a8 !important; line-height: 1.7; margin-bottom: 20px; }
.detail-section-label {
    font-size: 0.7rem; font-weight: 700; letter-spacing: 0.14em;
    text-transform: uppercase; color: #334a70 !important; margin-bottom: 6px;
}
.detail-skill-pill-wrap { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px; }
.detail-skill-pill {
    background: rgba(0,210,255,0.07); border: 1px solid rgba(0,210,255,0.15);
    color: #7aafc8 !important; border-radius: 99px; padding: 3px 11px;
    font-size: 0.78rem; font-weight: 500;
}
.detail-roadmap {
    font-size: 0.88rem; color: #7080a0 !important; line-height: 1.65;
    border-left: 2px solid rgba(255,220,50,0.25); padding-left: 14px; margin-top: 8px;
}
</style>
""", unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}

def hitung_skor():
    skor = {}
    for karir, syarat in data_karir.items():
        total = sum(st.session_state.answers.get(s, 0) for s in syarat)
        skor[karir] = round((total / len(syarat)) * 100, 1)
    return sorted(skor.items(), key=lambda x: x[1], reverse=True)


def halaman_awal():
    _, col, _ = st.columns([1, 2.2, 1])
    with col:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown('<div class="page-title">Temukan Karir IT<br>yang Tepat Buat Kamu</div>', unsafe_allow_html=True)
        st.markdown('<p class="page-sub">Jawab 20 pernyataan kami untuk bisa menganalisis kamu tuh cocoknya di bidang apa sih dalam dunia IT..</p>', unsafe_allow_html=True)
        st.markdown("""
        <div class="welcome-card">
            Sistem ini pakai <strong style="color:#00d2ff;">rule-based expert system</strong> buat mencocokkan pola pikir, gaya kerja, dan minatmu dengan 10 profesi IT yang relevan saat ini.
            Tidak ada jawaban benar atau salah, cukup jawab yang relate sama kamu ya.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="btn-start">', unsafe_allow_html=True)
        if st.button("Mulai Tes Karir →", use_container_width=True, type="primary"):
            st.session_state.step = 1
            st.session_state.answers = {}
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<br><br>", unsafe_allow_html=True)


def halaman_pertanyaan():
    idx = st.session_state.step - 1
    kode, teks = semua_pertanyaan[idx]
    total = len(semua_pertanyaan)
    current_val = st.session_state.answers.get(kode, 1)

    _, col, _ = st.columns([0.5, 3, 0.5])
    with col:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f'<div class="counter-pill">Pernyataan {idx + 1} dari {total}</div>', unsafe_allow_html=True)
        st.progress(idx / total)
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="question-card">
            <p class="question-text">{teks}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<p class="toggle-label">Pilihanmu</p>', unsafe_allow_html=True)

        # YA / TIDAK — pure st.button, no radio at all
        _, tc1, tc2, _ = st.columns([1.5, 1, 1, 1.5])

        with tc1:
            if st.button("Ya", key=f"ya_{idx}", use_container_width=True, type="primary" if current_val == 1 else "secondary"):
                st.session_state.answers[kode] = 1
                st.rerun()

        with tc2:
            if st.button("Tidak", key=f"tidak_{idx}", use_container_width=True, type="primary" if current_val == 0 else "secondary"):
                st.session_state.answers[kode] = 0
                st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        is_last = (idx == total - 1)
        next_label = "Lihat Hasil ✦" if is_last else "Selanjutnya →"

        if st.session_state.step > 1:
            _, nc1, nc2, _ = st.columns([0.2, 1, 1, 0.2])
            with nc1:
                if st.button("← Sebelumnya", key="prev", use_container_width=True, type="secondary"):
                    st.session_state.answers[kode] = current_val
                    st.session_state.step -= 1
                    st.rerun()
            with nc2:
                if st.button(next_label, key="next", use_container_width=True, type="primary"):
                    st.session_state.answers[kode] = current_val
                    st.session_state.step += 1
                    st.rerun()
        else:
            _, _, nc2, _ = st.columns([0.2, 1, 1, 0.2])
            with nc2:
                if st.button(next_label, key="next", use_container_width=True, type="primary"):
                    st.session_state.answers[kode] = current_val
                    st.session_state.step += 1
                    st.rerun()

        st.markdown("<br><br>", unsafe_allow_html=True)


def halaman_hasil():
    sorted_karir = hitung_skor()
    top3 = sorted_karir[:3]

    _, col, _ = st.columns([0.3, 3.4, 0.3])
    with col:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="page-title">Hasil Analisismu</div>', unsafe_allow_html=True)
        st.markdown('<p class="page-sub">Berdasarkan 20 pernyataan yang kamu jawab, berikut karir IT yang paling cocok untukmu.</p>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        rank_labels = ["01", "02", "03"]
        rank_cls    = ["lb-rank-1", "lb-rank-2", "lb-rank-3"]
        pct_cls     = ["lb-pct-1",  "lb-pct-2",  "lb-pct-3"]

        for i, (karir, pct) in enumerate(top3):
            st.markdown(f"""
<div class="lb-item">
  <div class="lb-rank {rank_cls[i]}">{rank_labels[i]}</div>
  <div class="lb-info">
    <div class="lb-title">{karir}</div>
  </div>
  <div>
    <div class="lb-pct {pct_cls[i]}">{pct:.0f}%</div>
    <div class="lb-pct-label">kecocokan</div>
  </div>
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="section-divider">
  <div class="section-divider-line"></div>
  <div class="section-divider-label">Detail &amp; Roadmap</div>
  <div class="section-divider-line"></div>
</div>
""", unsafe_allow_html=True)

        badge_cls    = ["badge-1", "badge-2", "badge-3"]
        badge_labels = ["Rank 01 — Terbaik", "Rank 02", "Rank 03"]

        detail_cols = st.columns(3, gap="medium")
        for i, (karir, pct) in enumerate(top3):
            d = detail_karir[karir]
            skills = [s.strip() for s in d["skill"].split(",")]
            pills  = "".join(f'<span class="detail-skill-pill">{s}</span>' for s in skills)
            with detail_cols[i]:
                st.markdown(f"""
<div class="detail-card">
  <div class="detail-rank-badge {badge_cls[i]}">{badge_labels[i]}</div>
  <div class="detail-name">{karir}</div>
  <div class="detail-desc">{d['penjelasan']}</div>
  <div class="detail-section-label">Skill yang Dibutuhkan</div>
  <div class="detail-skill-pill-wrap">{pills}</div>
  <div class="detail-section-label">Roadmap Singkat</div>
  <div class="detail-roadmap">{d['roadmap']}</div>
</div>
""", unsafe_allow_html=True)

        st.markdown("<br><br>", unsafe_allow_html=True)
        _, bc, _ = st.columns([1, 1.5, 1])
        with bc:
            st.markdown('<div class="btn-start">', unsafe_allow_html=True)
            if st.button("↺  Ulangi Tes", use_container_width=True, type="primary"):
                st.session_state.step = 1
                st.session_state.answers = {}
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<br><br>", unsafe_allow_html=True)


total_q = len(semua_pertanyaan)
if st.session_state.step == 0:
    halaman_awal()
elif st.session_state.step <= total_q:
    halaman_pertanyaan()
else:
    halaman_hasil()