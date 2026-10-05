import streamlit as st
from src.model import TicketIntelligence

st.set_page_config(page_title="AI Support Intelligence", page_icon="🎫", layout="wide")
st.title("🎫 AI Support Ticket Intelligence")
st.caption("Destek taleplerini sınıflandırın, önceliklendirin ve benzer geçmiş kayıtları inceleyin.")

@st.cache_resource
def get_engine():
    return TicketIntelligence()

with st.form("ticket_form"):
    ticket = st.text_area("Müşteri destek mesajı", height=150, max_chars=5000,
                          placeholder="My card was charged twice and I need help...")
    top_k = st.slider("Benzer ticket sayısı", 1, 10, 3)
    submitted = st.form_submit_button("Analyze ticket", type="primary")

if submitted:
    if not ticket.strip():
        st.error("Lütfen analiz edilecek bir ticket girin.")
    else:
        try:
            result = get_engine().analyze(ticket, top_k)
            a, b, c, d = st.columns(4)
            a.metric("Category", result["category"], f"Güven {result['category_confidence']:.0%}")
            b.metric("Priority", result["priority"], f"Güven {result['priority_confidence']:.0%}")
            c.metric("Sentiment", result["sentiment"]["label"])
            d.metric("Suggested team", result["suggested_team"])
            if result["priority_reasons"]:
                st.info("Öncelik incelemesi: " + "; ".join(result["priority_reasons"]))
            st.subheader("Benzer geçmiş ticket'lar")
            if result["similar_tickets"]:
                st.dataframe(result["similar_tickets"], use_container_width=True, hide_index=True)
            else:
                st.info("Benzer kayıt bulunamadı.")
            st.caption("Model tahminleri destek ekibinin incelemesine yardımcı olur; otomatik karar değildir.")
        except Exception as exc:
            st.error(f"Analiz yapılamadı: {exc}")
