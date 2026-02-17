import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.db import save_intake, get_history

# Sayfa Konfigürasyonu
st.set_page_config(
    page_title="AI Su Takip Asistanı",
    page_icon="🌊",
    layout="wide"
)

# Stil Ayarları
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    </style>
    """, unsafe_allow_stdio=True)

# Oturum Durumu Yönetimi
if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

# Giriş Ekranı
if not st.session_state.tracker_started:
    st.title("🌊 Yapay Zeka Destekli Su Takip Asistanı")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(
            """
            ### Sağlıklı bir yaşam için su tüketiminizi takip edin!
            
            Bu uygulama, günlük su tüketiminizi kaydetmenize ve **Groq Llama 3** yapay zekası ile size özel analizler almanıza yardımcı olur.
            
            **Neler Yapabilirsiniz?**
            - 💧 Günlük su tüketiminizi mililitre (ml) cinsinden kaydedin.
            - 📊 Geçmiş tüketim verilerinizi grafiklerle görselleştirin.
            - 🤖 Yapay zekadan profesyonel sağlık ve motivasyon tavsiyeleri alın.
            
            *Başlamak için aşağıdaki butona tıklayın!*
            """
        )
        if st.button("Takibi Başlat"):
            st.session_state.tracker_started = True
            st.rerun()
            
    with col2:
        st.image("https://images.unsplash.com/photo-1548919973-5cfe5d4fc474?ixlib=rb-1.2.1&auto=format&fit=crop&w=500&q=60", caption="Su Hayattır!")

# Ana Dashboard
else:
    st.title("🌊 Su Tüketim Paneli")

    # Sidebar: Veri Girişi
    st.sidebar.header("💧 Yeni Kayıt")
    user_id = st.sidebar.text_input("Kullanıcı Kimliği", value="user1", help="Verilerinizi kaydetmek için benzersiz bir isim girin.")
    amount = st.sidebar.number_input("Tüketilen Miktar (ml)", min_value=0, max_value=5000, step=100, value=250)
    
    if st.sidebar.button("Kayıt Ekle"):
        if user_id and amount > 0:
            try:
                # Veritabanına kaydet
                save_intake(user_id, amount)
                st.sidebar.success(f"Başarılı: {amount} ml kaydedildi.")
                
                # AI Analizi
                with st.spinner('Yapay zeka analiz ediyor...'):
                    agent = WaterIntakeAgent()
                    feedback = agent.analyze_intake(float(amount) / 1000.0)
                    st.sidebar.info(f"🤖 **AI Tavsiyesi:**\n\n{feedback}")
            except Exception as e:
                st.sidebar.error(f"Hata oluştu: {e}")
        else:
            st.sidebar.warning("Lütfen geçerli bir miktar girin.")

    # Ana Alan: İstatistikler ve Grafikler
    col_stat1, col_stat2 = st.columns(2)
    
    # Verileri Çek
    history_data = get_history(user_id)
    
    if history_data:
        df = pd.DataFrame(history_data, columns=["Miktar (ml)", "Tarih"])
        df["Tarih"] = pd.to_datetime(df["Tarih"])
        
        # Bugünün Toplamı
        today = datetime.now().date()
        today_total = df[df["Tarih"].dt.date == today]["Miktar (ml)"].sum()
        
        with col_stat1:
            st.metric("Bugünkü Toplam Tüketim", f"{today_total} ml", delta=f"{today_total - 2000} ml (Hedef: 2000)")
            
        with col_stat2:
            st.metric("Toplam Kayıt Sayısı", len(df))

        st.markdown("---")
        
        # Görselleştirme
        tab1, tab2 = st.tabs(["📈 Tüketim Grafiği", "📋 Tüm Kayıtlar"])
        
        with tab1:
            st.subheader("Zaman İçinde Su Tüketimi")
            fig = px.line(df, x="Tarih", y="Miktar (ml)", title="Tüketim Trendi", markers=True)
            fig.update_layout(xaxis_title="Zaman", yaxis_title="Miktar (ml)")
            st.plotly_chart(fig, use_container_width=True)
            
        with tab2:
            st.subheader("Geçmiş Kayıt Listesi")
            st.dataframe(df, use_container_width=True)
    else:
        st.info("Henüz bir kayıt bulunamadı. Sol menüden ilk kaydınızı ekleyebilirsiniz!")

    # Alt Bilgi
    st.markdown("---")
    st.caption("© 2026 AI Su Takip Asistanı - Groq Llama 3 ile güçlendirilmiştir.")
