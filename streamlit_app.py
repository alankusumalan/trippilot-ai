"""TripPilot AI v0.1 - Streamlit user interface."""

import hmac
import json
from datetime import date, datetime, timedelta, timezone

import streamlit as st
from planner import generate_plan, rupiah, validate_trip

st.set_page_config(page_title="TripPilot AI", page_icon="🧭", layout="wide")


def get_secret(name: str) -> str:
    try:
        return str(st.secrets.get(name, ""))
    except Exception:
        return ""


api_key = get_secret("GROQ_API_KEY")
app_password = get_secret("APP_PASSWORD")

st.sidebar.title("🧭 TripPilot AI")
st.sidebar.caption("Your Smart Travel Planner • v0.1")

if not api_key or not app_password:
    st.error("Konfigurasi Secrets belum lengkap: GROQ_API_KEY dan APP_PASSWORD diperlukan.")
    st.stop()

password = st.sidebar.text_input("Password Demo", type="password")
if not hmac.compare_digest(password, app_password):
    st.title("🧭 Welcome to TripPilot AI")
    st.info("Masukkan password demo di sidebar untuk mengakses aplikasi.")
    st.stop()

if "trip_history" not in st.session_state:
    st.session_state.trip_history = []
if "latest_plan" not in st.session_state:
    st.session_state.latest_plan = None

page = st.sidebar.radio(
    "Navigasi", ["🗺️ Trip Planner", "📚 My Trips", "👤 About Developer"]
)
st.sidebar.divider()
st.sidebar.caption("Demo portofolio • Bukan layanan reservasi")

if page == "🗺️ Trip Planner":
    st.title("🧭 Plan Your Next Adventure")
    st.write("Isi kebutuhan perjalananmu, lalu TripPilot AI akan menyusun itinerary awal.")
    st.warning(
        "Versi 0.1 belum mengecek cuaca, harga tiket, jam buka, rute, atau "
        "ketersediaan secara langsung. Semua biaya adalah estimasi perencanaan."
    )

    with st.form("trip_form"):
        destination = st.text_input("Destinasi", placeholder="Contoh: Yogyakarta")
        left, right = st.columns(2)
        with left:
            start_date = st.date_input(
                "Tanggal mulai", value=date.today() + timedelta(days=7),
                min_value=date.today(),
            )
            days = st.number_input("Durasi (hari)", min_value=1, max_value=7, value=3)
            people = st.number_input("Jumlah peserta", min_value=1, max_value=10, value=2)
        with right:
            budget = st.number_input(
                "Total budget rombongan (Rp)",
                min_value=100_000, value=3_000_000, step=100_000,
            )
            style = st.selectbox(
                "Gaya perjalanan", ["Hemat", "Seimbang", "Nyaman"]
            )
            transport = st.selectbox(
                "Transportasi", ["Transportasi umum", "Kendaraan pribadi", "Campuran"]
            )
        interests = st.multiselect(
            "Minat", ["Alam", "Kuliner", "Budaya", "Fotografi", "Santai", "Petualangan"],
            default=["Alam", "Kuliner"],
        )
        notes = st.text_area(
            "Catatan tambahan (opsional)",
            placeholder="Contoh: membawa anak, hindari perjalanan malam, suka wisata alam",
        )
        submitted = st.form_submit_button("✨ Generate Trip Plan", type="primary")

    if submitted:
        trip = {
            "destination": destination.strip(),
            "start_date": start_date.isoformat(),
            "days": int(days),
            "people": int(people),
            "budget": int(budget),
            "style": style,
            "transport": transport,
            "interests": interests,
            "notes": notes.strip(),
        }
        errors = validate_trip(trip)
        if errors:
            for message in errors:
                st.warning(message)
        else:
            with st.spinner("TripPilot AI sedang menyusun itinerary..."):
                try:
                    plan = generate_plan(trip, api_key)
                except Exception as exc:
                    st.error(
                        "Gagal membuat itinerary. Periksa API key, kuota Groq, "
                        "dan koneksi aplikasi."
                    )
                    st.caption(f"Jenis error: {type(exc).__name__}")
                else:
                    item = {
                        "trip": trip,
                        "plan": plan,
                        "created_at": datetime.now(timezone.utc).isoformat(),
                    }
                    st.session_state.trip_history.append(item)
                    st.session_state.latest_plan = item
                    st.success("Draft perjalanan berhasil dibuat!")

    if st.session_state.latest_plan:
        item = st.session_state.latest_plan
        st.divider()
        st.subheader(f"📍 Itinerary: {item['trip']['destination']}")
        st.caption(
            f"{item['trip']['days']} hari • {item['trip']['people']} orang • "
            f"Budget total {rupiah(item['trip']['budget'])}"
        )
        st.markdown(item["plan"])
        st.download_button(
            "⬇️ Download Itinerary (.md)",
            data=item["plan"],
            file_name="trippilot_itinerary.md",
            mime="text/markdown",
        )

elif page == "📚 My Trips":
    st.title("📚 My Trips")
    history = st.session_state.trip_history
    st.metric("Rencana perjalanan sesi ini", len(history))
    st.info("Riwayat hanya disimpan selama sesi aktif. Unduh JSON sebagai backup.")
    if not history:
        st.write("Belum ada itinerary. Buat di halaman Trip Planner terlebih dahulu.")
    else:
        for index, item in enumerate(reversed(history), 1):
            trip = item["trip"]
            with st.expander(f"{index}. {trip['destination']} — {trip['days']} hari"):
                st.caption(
                    f"Mulai {trip['start_date']} • {trip['people']} orang • "
                    f"{rupiah(trip['budget'])}"
                )
                st.markdown(item["plan"])
        st.download_button(
            "⬇️ Backup Semua Rencana (.json)",
            data=json.dumps(history, ensure_ascii=False, indent=2),
            file_name="trippilot_history.json",
            mime="application/json",
        )
        if st.button("🗑️ Hapus Riwayat Sesi"):
            st.session_state.trip_history = []
            st.session_state.latest_plan = None
            st.rerun()

elif page == "👤 About Developer":
    st.title("👤 About TripPilot AI")
    st.subheader("Kusuma co")
    st.write("Aspiring AI Engineer | Python & Generative AI Enthusiast")
    st.write(
        "TripPilot AI adalah proyek portofolio untuk mempelajari pengembangan "
        "aplikasi LLM dengan Python, Streamlit, dan Groq API."
    )
    st.markdown("**Tech Stack:** Python • Streamlit • Groq • GPT-OSS")
    st.info(
        "Roadmap: integrasi data cuaca → geocoding & peta → tool calling "
        "→ evaluasi kualitas itinerary."
    )

st.divider()
st.caption("🧭 TripPilot AI • Travel smarter, explore further • v0.1")
