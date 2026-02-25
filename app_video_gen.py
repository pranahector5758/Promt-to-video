import streamlit as st
import replicate
import os
import requests

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Prompt to Video Generator", page_icon="🎬", layout="centered")

st.title("🎬 Prompt to Video Generator")
st.markdown("Ubah teks menjadi video pendek (GIF/MP4) secara instan!")

# 2. SISTEM KEAMANAN API KEY
# Mencoba mengambil dari Secrets (jika sudah online) atau input manual (jika lokal)
if "REPLICATE_API_TOKEN" in st.secrets:
    replicate_api = st.secrets["REPLICATE_API_TOKEN"]
else:
    replicate_api = st.sidebar.text_input("Masukkan Replicate API Token", type="password")

# 3. INPUT USER
prompt = st.text_area("📝 Deskripsikan video yang ingin dibuat:", 
                      placeholder="Contoh: A cinematic shot of a futuristic city at night, neon lights, 4k")

# Opsi Tambahan di Sidebar
with st.sidebar:
    st.header("⚙️ Pengaturan")
    num_frames = st.slider("Jumlah Frame", 8, 50, 24)
    fps = st.slider("FPS (Kecepatan)", 8, 24, 8)

# 4. PROSES GENERATE
if st.button("🚀 Buat Video Sekarang", type="primary", use_container_width=True):
    if not replicate_api:
        st.error("⚠️ Masukkan API Token di sidebar terlebih dahulu!")
    elif len(prompt) < 10:
        st.warning("⚠️ Prompt terlalu pendek, berikan deskripsi lebih detail ya.")
    else:
        with st.spinner("🤖 AI sedang merancang video Anda di server..."):
            try:
                # Setting API Token ke sistem
                os.environ["REPLICATE_API_TOKEN"] = replicate_api
                
                # INI ADALAH FUNGSI REPLICATE.RUN YANG DIMAKSUD
                # Menggunakan model Zeroscope V2 XL (Kualitas Bagus)
                output = replicate.run(
                    "anotherjesse/zeroscope-v2-xl:9f747673587428c895f39f794b68e7ec89308be73167195155e81f18e9f564f5",
                    input={
                        "prompt": prompt,
                        "num_frames": num_frames,
                        "fps": fps,
                        "width": 576,
                        "height": 320
                    }
                )
                
                # Output biasanya berupa list URL, ambil yang pertama
                video_url = output[0]
                
                st.success("✅ Video Berhasil Dibuat!")
                
                # Tampilkan Video
                st.video(video_url)
                
                # Tombol Download
                video_data = requests.get(video_url).content
                st.download_button(
                    label="📥 Download Video (MP4)",
                    data=video_data,
                    file_name="ai_generated_video.mp4",
                    mime="video/mp4",
                    use_container_width=True
                )
                
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

st.divider()
st.caption("Aplikasi ini berjalan menggunakan Replicate API Cloud.")