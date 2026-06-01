import streamlit as st
import plotly.express as px
import pandas as pd

# 1. 페이지 설정
st.set_page_config(
    page_title="나의 프로필 | 자기소개",
    page_icon="👋",
    layout="wide"
)

# --- 사이드바 영역 (프로필 사진 및 인적사항) ---
with st.sidebar:
    st.header("👤 Profile")
    # 최신 Streamlit 표준 문법: unsafe_allow_html=True 사용
    st.markdown("<h1 style='text-align: center; font-size: 100px;'>👨‍💻</h1>", unsafe_allow_html=True)
    st.subheader("홍길동 (Gildong Hong)")
    st.write("✉️ email@example.com")
    st.write("🌐 [GitHub Repository](https://github.com)")
    st.write("📝 [Tech Blog](https://velog.io)")
    
    st.divider()
    st.markdown("**MOTO**\n\n*\"어제보다 성장하는 개발자\"*")

# --- 메인 화면 영역 ---
st.title("👋 안녕하세요, 홍길동입니다!")
st.subheader("데이터와 웹 기술로 일상을 편리하게 만드는 개발자입니다.")

st.divider()

# 2. 자기소개 및 핵심 역량 (2컬럼 배치)
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 🎯 About Me")
    st.markdown("""
    - **성장 지향**: 새로운 기술을 배우고 적용하는 것에 두려움이 없습니다.
    - **문제 해결**: 복잡한 비즈니스 로직을 효율적인 코드로 시각화하는 것을 좋아합니다.
    - **협업**: 명확한 커뮤니케이션과 문서화를 중요하게 생각합니다.
    """)

with col2:
    st.markdown("### 📊 Tech Skills")
    # 보유 기술 데이터
    skills_data = pd.DataFrame({
        "Skill": ["Python", "Streamlit", "SQL", "Docker", "Git"],
        "Level": [90, 85, 75, 60, 80]
    })
    fig = px.bar(
        skills_data, 
        x="Level", 
        y="Skill", 
        orientation="h",
        text="Level",
        color="Level",
        color_continuous_scale="Blues"
    )
    # 안전한 Plotly 레이아웃 설정 (X축 범위 지정)
    fig.update_layout(
        xaxis=dict(range=[0, 100]), 
        showlegend=False, 
        height=250, 
        margin=dict(l=0, r=0, t=0, b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# 3. 경력 및 프로젝트 (탭으로 분리)
st.markdown("### 💼 Experience & Projects")
tab1, tab2 = st.tabs(["경력 사항", "주요 프로젝트"])

with tab1:
    st.markdown("""
    - **ABC 테크** | *데이터 분석가 (2024.01 ~ 현재)*
        - 대시보드 개발 및 자동화 파이프라인 구축
    - **XYZ 스타트업** | *주니어 개발자 (2022.03 ~ 2023.12)*
        - 서비스 백엔드 기능 개발 및 유지보수
    """)

with tab2:
    st.markdown("#### 🚀 프로젝트 1: Streamlit 기반 모니터링 대시보드")
    st.caption("2025.05 - 2025.06 (개인 프로젝트)")
    st.markdown("""
    - **설명**: 사내 데이터를 실시간으로 시각화하는 대시보드 웹 앱 구축
    - **성과**: 수작업 리포트 작성 시간 50% 단축
    - **사용 기술**: `Python`, `Streamlit`, `Pandas`, `Plotly`
    """)

st.divider()

# 4. 인터랙티브 기능 (방명록 남기기)
st.markdown("### 💬 방명록을 남겨주세요!")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.form(key="guestbook_form", clear_on_submit=True):
    name = st.text_input("이름", placeholder="닉네임도 좋아요")
    message = st.text_area("메시지", placeholder="응원의 한마디를 남겨주세요!")
    submit_button = st.form_submit_button(label="등록하기")

if submit_button and name and message:
    st.session_state.messages.append({"name": name, "message": message})
    st.success("방명록이 등록되었습니다!")

if st.session_state.messages:
    for msg in reversed(st.session_state.messages):
        st.markdown(f"**👤 {msg['name']}**: {msg['message']}")