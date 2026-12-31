import streamlit as st

st.set_page_config(
    page_title="finapp2",
    page_icon="⚖️",
    layout="centered",
)

st.title("finapp2 절차 안내")
st.caption("통합앱.ipynb의 분기 로직을 옮겨와 Streamlit Cloud에서 실행하는 기본 골격입니다.")

# TODO: 통합앱.ipynb에 있던 단계별 선택지·안내 문구로 교체하세요.
SCENARIOS = {
    "지급명령 신청 전 확인": "채권·차용증 등 서면 입증자료와 상대방 인적사항을 먼저 정리합니다.",
    "재산명시·채무불이행자명부": "집행권원 확보 후 재산 파악 절차를 검토합니다.",
    "압류 및 추심 진행": "예금·채권 등 대상 자산을 특정해 압류·추심 명령을 신청합니다.",
}

selected = st.selectbox("확인할 절차를 선택하세요.", list(SCENARIOS.keys()))
memo = st.text_input("사건 메모(선택)", placeholder="예: 판결문 보유 여부, 상대방 계좌 정보")

st.divider()
st.subheader("안내")
st.write(SCENARIOS[selected])

if memo:
    st.info(f"메모: {memo}")
