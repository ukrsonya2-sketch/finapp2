from datetime import date, datetime
import streamlit as st

st.set_page_config(page_title="소상공인 살리는 신용교육앱", page_icon="⚖️", layout="centered")


def parse_ymd(raw: str):
    s = raw.strip().replace(".", "-").replace("/", "-")
    for fmt in ("%Y-%m-%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


DATA = {
    "민사": [
        (False, "공시송달(전자송달 불가) / 7일 송달간주 / 지급명령 2주 이의신청"),
        (False, "답변서 30일(무변론판결 주의, 민소법 제257조) / 준비서면·요약서"),
        (True, "시효: 상사(5년)·민사(10년)·불법행위(3·10년) / 청산법인(청산인)"),
        (True, "항소: 판결서 정본 송달 후 14일(2주)"),
    ],
    "형사": [
        (False, "피의자/피고인 · 대리인 출석 예외(형소법 제277조·불출석 요건)"),
        (True, "무죄추정(헌법 제27조 제4항) · 14일 자동통보 · 의견서"),
        (True, "합의부·공선법(6·3·3) · 21일·대법원 2009모1032 · 기일 후 제한"),
        (False, "사선/국선변호인(제10조) · 약식 7일 정식재판 · 형사 항소 14일"),
    ],
    "압류": [
        (False, "재산명시 병행(기각·취소·정지, 단독 감치 주의) · 확정 집행권원(10년)"),
        (True, "연체정보 7년 · 새도약기금(1660-0705) · 신용교육·내일배움카드"),
        (False, "생계비 비교 · 추심권원/양도/신용정보 해제 · 전입신고 직권해지"),
        (False, "폐문부재 공시송달 · 개인회생 · 마음건강 바우처"),
    ],
}

PARTY_MAP = {
    "민사": "피고",
    "형사": "피의자/피고인",
    "압류": "채무자",
}

st.title("소상공인 살리는 신용교육앱")

if "reset_seq" not in st.session_state:
    st.session_state.reset_seq = 0
if "show_summary" not in st.session_state:
    st.session_state.show_summary = False

seq = st.session_state.reset_seq

cat = st.selectbox("유형:", list(DATA.keys()), key=f"cat_{seq}")

selected_items = []
for idx, (is_final, label) in enumerate(DATA[cat]):
    tag = " **[확정/시효]**" if is_final else ""
    checked = st.checkbox(f"{label}{tag}", key=f"chk_{seq}_{cat}_{idx}")
    if checked:
        selected_items.append(label)

col1, col2 = st.columns(2)
with col1:
    d_base_raw = st.text_input(
        "기준일", placeholder="기준일 YYYY-MM-DD", key=f"d_base_{seq}"
    )
with col2:
    d_app_raw = st.text_input(
        "항소기준일", placeholder="항소기준일 YYYY-MM-DD", key=f"d_app_{seq}"
    )

col3, col4, col5, col6 = st.columns([2, 2, 1, 1])
with col3:
    seized = st.number_input("압류액:", min_value=0, step=10000, key=f"seized_{seq}")
with col4:
    limit = st.number_input("생계비:", min_value=0, step=10000, key=f"limit_{seq}")
with col5:
    st.write("")
    if st.button("요약", type="primary", use_container_width=True):
        st.session_state.show_summary = True
with col6:
    st.write("")
    if st.button("초기화", use_container_width=True):
        st.session_state.reset_seq += 1
        st.session_state.show_summary = False
        st.rerun()

if st.session_state.show_summary:
    today = date.today()
    lines = [f"[{cat}] 호칭: {PARTY_MAP[cat]}"]

    if d_base_raw.strip():
        dt = parse_ymd(d_base_raw)
        if dt:
            el = (today - dt).days
            lines.append(
                f"기준일 {el}일 | 14일통보:{el > 14} | 21일:{21 - el}일 | 30일:{30 - el}일"
            )
        else:
            lines.append("기준일 형식 오류 (YYYY-MM-DD)")

    if d_app_raw.strip():
        dt = parse_ymd(d_app_raw)
        if dt:
            el = (today - dt).days
            lines.append(f"항소 {el}일 | 14일:{14 - el}일")
        else:
            lines.append("항소기준일 형식 오류 (YYYY-MM-DD)")

    if seized or limit:
        diff = seized - limit
        if diff <= 0:
            lines.append("전액해제 검토")
        else:
            lines.append(f"{diff:,}원 초과(일부해제 검토)")

    lines.append("선택: " + (", ".join(selected_items) if selected_items else "없음"))

    st.divider()
    st.code("\n".join(lines), language="text")
