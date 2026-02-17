import os
import logging
from typing import List, Optional
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage
from langchain_core.language_models import BaseChatModel
from dotenv import load_dotenv

# Yapılandırma ve Loglama
load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WaterIntakeAgent:
    """Su tüketimi analizi yapan profesyonel AI ajanı."""
    
    def __init__(self, model_name: str = "llama-3.3-70b-versatile", temperature: float = 0.6):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            logger.error("GROQ_API_KEY bulunamadı. Lütfen .env dosyasını kontrol edin.")
            raise ValueError("GROQ_API_KEY is missing")
            
        self.llm: BaseChatModel = ChatGroq(
            model=model_name,
            temperature=temperature,
            groq_api_key=self.api_key
        )
        self.history: List[BaseMessage] = []

    def _build_system_prompt(self) -> SystemMessage:
        return SystemMessage(content=(
            "Sen profesyonel bir sağlık ve beslenme asistanısın. "
            "Kullanıcıların günlük su tüketimlerini analiz eder ve bilimsel verilere dayalı geri bildirim verirsin. "
            "Yanıtların kısa, öz, motive edici ve Türkçe olmalıdır. "
            "Eğer tüketim yetersizse artırması için pratik öneriler sun, aşırıysa olası riskleri nazikçe belirt."
        ))

    def analyze_intake(self, intake_liters: float) -> str:
        """Kullanıcının su tüketimini analiz eder."""
        try:
            system_message = self._build_system_prompt()
            human_message = HumanMessage(content=(
                f"Bugün toplam {intake_liters} litre su tükettim. "
                "Bu miktarı analiz et ve bana profesyonel bir geri bildirim ver."
            ))
            
            messages = [system_message, human_message]
            response = self.llm.invoke(messages)
            
            # Geri bildirimi logla
            logger.info(f"Analiz tamamlandı: {intake_liters}L")
            
            return response.content.strip()
            
        except Exception as e:
            error_msg = f"Analiz sırasında bir hata oluştu: {str(e)}"
            logger.error(error_msg)
            
            if "rate_limit_exceeded" in str(e).lower():
                return "Hata: Groq API hız sınırına ulaşıldı. Lütfen biraz bekleyin."
            elif "authentication" in str(e).lower():
                return "Hata: API anahtarı geçersiz. Lütfen ayarlarınızı kontrol edin."
            
            return "Şu anda teknik bir aksaklık nedeniyle analiz yapamıyorum."

if __name__ == "__main__":
    # Test Kullanımı
    try:
        agent = WaterIntakeAgent()
        test_intake = 2.5
        print(f"\n--- Su Tüketimi Analizi ({test_intake}L) ---\n")
        feedback = agent.analyze_intake(test_intake)
        print(feedback)
    except Exception as e:
        print(f"Başlatma hatası: {e}")
