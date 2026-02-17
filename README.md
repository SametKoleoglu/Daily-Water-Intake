## 🌊 AI Su Takip Asistanı (DailyWaterIntake)

Günlük su tüketiminizi kaydedip **yapay zeka destekli** (Groq Llama 3) geri bildirimler almanızı sağlayan, modern mimariye sahip bir Python projesidir.  
Proje, **Streamlit tabanlı bir dashboard** ve **FastAPI tabanlı bir REST API** içerir. Veriler yerel bir **SQLite** veritabanında tutulur.

---

## 🔧 Teknolojiler ve Mimarî

- **Python**
- **FastAPI** – REST API katmanı
- **Streamlit** – Web tabanlı dashboard
- **SQLite** – Kalıcı veri saklama
- **LangChain + Groq (Llama 3)** – Yapay zeka tabakası
- **Plotly** – Veri görselleştirme
- **python-dotenv** – Ortam değişkeni yönetimi

Genel mimari:

- Kullanıcı, Streamlit arayüzünden su tüketim kaydı oluşturur.
- Kayıt, SQLite veritabanına yazılır.
- Aynı veri, Groq üzerinden çalışan **WaterIntakeAgent** tarafından analiz edilir.
- Kullanıcıya Türkçe, profesyonel ve motive edici tavsiyeler gösterilir.

---

## 📁 Proje Yapısı

Ana dosya ve klasörler:

- `src/dashboard.py`  
  Streamlit tabanlı kullanıcı arayüzü (dashboard).

- `src/agent.py`  
  Groq Llama 3 ile çalışan yapay zeka ajanı (**WaterIntakeAgent**).

- `src/api.py`  
  FastAPI uygulaması.  
  - `POST /save` – Su tüketimini kaydeder ve AI analizi döner.  
  - `GET /history/{user_id}` – Belirli kullanıcının geçmiş tüketim verilerini döner.

- `src/db.py`  
  Veritabanı katmanı.  
  - `init_db()` – Tabloları oluşturur.  
  - `save_intake(user_id, amount_ml)` – Kayıt ekler.  
  - `get_history(user_id)` – Geçmişi listeler.

- `src/logger.py`  
  Uygulama loglarını yöneten basit loglama yardımcıları.

- `.env`  
  Ortam değişkenlerini içeren dosya.

---

## ⚙️ Kurulum

### 1. Gerekli Ön Koşullar

- Python 3.10+ (önerilir)
- Sanal ortam kullanmanız tavsiye edilir.

### 2. Depoyu Klonlayın

```bash
git clone https://github.com/SametKoleoglu/Daily-Water-Intake.git
cd DailyWaterIntake
```

### 3. Sanal Ortam Oluşturun ve Aktifleştirin

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# veya
source venv/bin/activate  # macOS / Linux
```

### 4. Bağımlılıkları Kurun

Projede kullanılan başlıca paketler:

- fastapi  
- uvicorn  
- streamlit  
- langchain  
- langchain-groq  
- python-dotenv  
- plotly  
- pandas  

Eğer bir `requirements.txt` dosyası oluşturduysanız:

```bash
pip install -r requirements.txt
```

Ya da manuel:

```bash
pip install fastapi uvicorn streamlit langchain langchain-groq python-dotenv plotly pandas
```

---

## 🔑 Ortam Değişkenleri (.env)

Proje kök dizinindeki `.env` dosyasında aşağıdaki değişkenler tanımlanmalıdır:

```env
GROQ_API_KEY=your_groq_api_key_here
DB_NAME=water_intake.db

# (Opsiyonel) Daha önce kullandıysanız:
GOOGLE_API_KEY=your_google_api_key_here
```

- `GROQ_API_KEY`: Groq hesabınızdan aldığınız API anahtarı.  
- `DB_NAME`: SQLite veritabanı dosya adı (varsayılan: `water_intake.db`).

---

## 🚀 Çalıştırma

### 1. API Sunucusunu Başlatma (FastAPI)

```bash
uvicorn src.api:app --reload
```

Çalıştıktan sonra:

- API kök adresi: http://127.0.0.1:8000  
- Swagger dokümantasyon: http://127.0.0.1:8000/docs  
- ReDoc dokümantasyon: http://127.0.0.1:8000/redoc

### 2. Dashboard’u Başlatma (Streamlit)

Yeni bir terminalde (aynı sanal ortam aktifleştirilmişken):

```bash
streamlit run "src/dashboard.py"
```

Genelde aşağıdaki adresten erişebilirsiniz:

- http://localhost:8501

---

## 🧠 Yapay Zeka Davranışı

`src/agent.py` içindeki **WaterIntakeAgent**:

- Groq üzerinden `llama-3.3-70b-versatile` modelini kullanır.
- Kullanıcının günlük su tüketimini litre cinsinden alır.
- Sistem mesajında kendisini **profesyonel sağlık ve beslenme asistanı** olarak tanımlar.
- Türkçe, kısa, net, bilimsel temelli fakat motive edici geri bildirim üretir.
- Hata durumlarında (ör. API anahtarı hatalı, rate limit, vb.) kullanıcıya anlaşılır Türkçe mesajlar döner.

---

## 💻 Kullanım Senaryosu

1. Dashboard’u açın: `streamlit run dashboard.py`
2. Sol taraftan:
   - Bir **Kullanıcı Kimliği** girin (ör. `user1`).
   - Gün içinde içtiğiniz su miktarını **ml** cinsinden yazın.
   - “Kayıt Ekle” butonuna tıklayın.
3. Sağda:
   - Kayıt veritabanına yazılır.
   - Yapay zeka tüketiminizi analiz eder ve Türkçe tavsiyelerde bulunur.
4. Ana ekranda:
   - Bugünkü toplam tüketimi görürsünüz.
   - Tüm geçmiş kayıtlarınızı grafik ve tablo halinde inceleyebilirsiniz.

---

## 🧪 Geliştiriciler İçin Notlar

- Kod isimlendirmesi bilinçli olarak **İngilizce**,  
  yorum satırları ve son kullanıcı metinleri **Türkçe** tutulmuştur.
- Veritabanı migration ihtiyacı olursa `src/db.py` üzerinden tablo yapısı güncellenebilir.
- AI ajanının davranışını özelleştirmek için:
  - `src/agent.py` içindeki sistem mesajını düzenleyebilirsiniz.
  - Kullanılan modeli veya sıcaklık (temperature) ayarını değiştirebilirsiniz.

---

## ⚠️ Uyarı

Bu proje, **tıbbi tavsiye** yerine geçmez.  
Verilen geri bildirimler, yalnızca bilgilendirme ve motivasyon amaçlıdır. Herhangi bir sağlık sorununuz için mutlaka bir uzmana danışın.
