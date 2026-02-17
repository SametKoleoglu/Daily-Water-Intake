from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.agent import WaterIntakeAgent
from src.db import save_intake, get_history
from src.logger import log_message

app = FastAPI(
    title="Su Tüketim Takip API",
    description="Yapay zeka destekli su tüketim takip ve analiz servisi",
    version="1.0.0"
)

# Global ajan örneği
try:
    agent = WaterIntakeAgent()
except Exception as e:
    log_message(f"Ajan başlatılamadı: {e}")
    agent = None

class IntakeRecordRequest(BaseModel):
    user_id: str = Field(..., example="user123", description="Kullanıcının benzersiz kimliği")
    amount_ml: int = Field(..., gt=0, example=250, description="Tüketilen su miktarı (ml)")

@app.post("/save", summary="Su tüketimini kaydet ve analiz et")
async def save_water_intake(request: IntakeRecordRequest):
    """
    Kullanıcının su tüketimini veritabanına kaydeder ve AI analizi döndürür.
    """
    try:
        # Veritabanına kaydet
        save_intake(request.user_id, request.amount_ml)
        
        # AI Analizi (Litre cinsinden gönderiyoruz)
        analysis = "AI Analizi şu an devre dışı."
        if agent:
            analysis = agent.analyze_intake(request.amount_ml / 1000.0)
            
        log_message(f"Kayıt başarılı - Kullanıcı: {request.user_id}, Miktar: {request.amount_ml}ml")
        
        return {
            "status": "success",
            "message": "Tüketim başarıyla kaydedildi.",
            "analysis": analysis
        }
    except Exception as e:
        log_message(f"API Hatası (save): {e}")
        raise HTTPException(status_code=500, detail="Sunucu hatası oluştu.")

@app.get("/history/{user_id}", summary="Kullanıcı geçmişini getir")
async def get_water_history(user_id: str):
    """
    Belirli bir kullanıcının tüm su tüketim geçmişini listeler.
    """
    try:
        history = get_history(user_id)
        # Liste formatını daha okunabilir hale getirelim
        formatted_history = [
            {"amount_ml": m, "timestamp": t} for m, t in history
        ]
        return {
            "user_id": user_id,
            "history": formatted_history
        }
    except Exception as e:
        log_message(f"API Hatası (history): {e}")
        raise HTTPException(status_code=500, detail="Geçmiş veriler alınırken hata oluştu.")
