import streamlit as st
import time
import random

st.set_page_config(
    page_title="Happy Birthday 💖",
    page_icon="🎂",
    layout="centered"
)

# ===== TEMA WARNA PINK / CREAM =====
st.markdown("""
<style>
.stApp {
    background-color: #fff4ee;
}
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown("# 🎉 Selamat Ulang Tahun 🎉")
st.markdown("## 💖 Untuk Nurul Tersayang 💖")
st.markdown("---")

# ===== KARTU UCAPAN =====
with st.container():
    st.subheader("📜 Surat Kecil Untukmu")
    st.caption("dibaca pelan-pelan yaa 🤍")

    message = (
        "Halooo Nurul sayang cintaku duniakuuu...\n\n"
        "Selamat ulang tahun yaa cantik, aku sayaang banget sama kamu, "
        "aku harap apa yang kamu ingin capai segera kamu dapatkan.\n\n"
        "Terimakasih banyak ya sayang udah nemenin aku kurang lebih setengah tahun ini, "
        "aku harap kamu bakal terus sama aku kedepannya dan aku jadi orang yg nemenin kamu "
        "disaat kamu susah, senang, dan dikondisi apapun.\n\n"
        "Semoga kita saling tumbuh dan berkembang menjadi lebih baik ya sayangku. "
        "Aku janji aku bakal usahakan yang terbaik buat kamu sayang.\n\n"
        "Semangaat terus kuliahnya ya meski cape dan banyak tugas, "
        "jadiin aku tempat kamu cerita yang nyaman ya sayang.\n\n"
        "Jangan takut-takut terus buat masa depan kamu ya sayang, "
        "bagi cerita dan masa depan kamu sama aku biar kita bangun masa depan "
        "yang lebih cerah dan sukses ya sayang.\n\n"
        "Makasii buat semuanya ya sayaang,\n"
        "wish u all the best <3\n\n"
        "Salam hangat,\n"
        "Gilfan"
    )

    box = st.empty()
    typed = ""

    for ch in message:
        typed += ch
        box.markdown(f"> {typed}")
        time.sleep(0.012)

st.markdown("---")

# ===== PILIHAN PERASAAN =====
st.markdown("## 💕 Setelah baca ini, perasaan kamu gimana? 💕")

choice = st.radio(
    "Pilih satu yaa 🤍",
    (
        "😊 Aku senyum",
        "🥹 Aku terharu",
        "❤️ Aku ngerasa disayang banget"
    )
)

# ===== ANIMASI LOVE SETELAH MEMILIH =====
if choice:
    st.balloons()

    if "senyum" in choice:
        st.success("Kalau kamu senyum, aku ikut bahagia 🤍")
    elif "terharu" in choice:
        st.success("Aku tulis ini dari hati, makasih sudah ngerasa 🤍")
    else:
        st.success("Karena kamu memang sangat disayang 🤍")

    st.markdown("### 💖 Love is in the air 💖")

    # animasi love mengalir
    area = st.empty()
    for _ in range(20):
        hearts = " ".join(
            random.choice(["❤️", "💖", "💗", "💞", "✨", "🌸"])
            for _ in range(random.randint(6, 12))
        )
        area.markdown(f"<h2 style='text-align:center'>{hearts}</h2>", unsafe_allow_html=True)
        time.sleep(0.15)

st.markdown("---")
st.caption("dibuat dengan penuh rasa sayang 🤍")sa sayang 🤍")
