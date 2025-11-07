
import streamlit as st

# 밤하늘 느낌의 배경 스타일 적용
st.markdown(
    """
    <style>
    body, .stApp, .stMarkdown, .stText, .stTitle, .stHeader, .stSubheader, .stInfo, .stAlert, .stDataFrame, .stTable, .stCaption, .stRadio, .stSelectbox, .stTextInput, .stTextArea, .stNumberInput, .stSlider, .stCheckbox, .stExpander, .stForm, .stFormSubmitButton, .stMetric, .stCodeBlock, .stException, .stError, .stWarning, .stSuccess, .stJson, .stImage, .stVideo, .stAudio, .stDownloadButton, .stFileUploader, .stColorPicker, .stDateInput, .stTimeInput, .stProgress, .stSpinner, .stTooltip, .stPopover, .stTabs, .stTab, .stBadge, .stLink, .stMarkdownContainer, .stMarkdownBlock, .stMarkdownText, .stMarkdownTitle, .stMarkdownHeader, .stMarkdownSubheader, .stMarkdownInfo, .stMarkdownAlert, .stMarkdownTable, .stMarkdownCaption, .stMarkdownCode, .stMarkdownException, .stMarkdownError, .stMarkdownWarning, .stMarkdownSuccess, .stMarkdownJson, .stMarkdownImage, .stMarkdownVideo, .stMarkdownAudio, .stMarkdownDownloadButton, .stMarkdownFileUploader, .stMarkdownColorPicker, .stMarkdownDateInput, .stMarkdownTimeInput, .stMarkdownProgress, .stMarkdownSpinner, .stMarkdownTooltip, .stMarkdownPopover, .stMarkdownTabs, .stMarkdownTab, .stMarkdownBadge, .stMarkdownLink {
        color: #fff !important;
    }
    /* 별자리 버튼 텍스트만 검은색 */
    button[kind="secondary"] div[data-testid="stMarkdownContainer"],
    .stButton>button {
        color: #111 !important;
        font-weight: bold;
        background: rgba(255,255,255,0.85);
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        transition: 0.2s;
    }
    .stButton>button:hover {
        background: #ffe066;
        color: #222 !important;
    }
    body {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        min-height: 100vh;
        /* 별 + 은하수 이미지 레이어 */
        background-image:
            url('https://cdn.pixabay.com/photo/2016/11/29/09/32/galaxy-1867310_1280.jpg'), /* 은하수 */
            url('https://cdn.pixabay.com/photo/2013/07/12/15/55/star-150345_1280.png'),      /* 별 */
            linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        background-repeat: no-repeat, repeat, no-repeat;
        background-size: cover, 120px, cover;
        background-position: center center, left top, left top;
        opacity: 1;
    }
    .stApp {
        background: transparent;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🌟 오늘의 별자리 운세 - 오하아사")
st.write("자신의 별자리를 선택하면 오늘의 운세와 조언을 확인할 수 있습니다.")

# 12별자리 목록
zodiacs = [
    "물병자리", "물고기자리", "양자리", "황소자리", "쌍둥이자리", "게자리",
    "사자자리", "처녀자리", "천칭자리", "전갈자리", "사수자리", "염소자리"
]

# 임시 운세 데이터 (실제 서비스에서는 API나 DB 연동)
horoscopes = {
    "물병자리": {"rank": 3, "advice": "새로운 시도를 두려워하지 마세요.", "fortune": "오늘은 평소와 다른 일이 생길 수 있습니다."},
    "물고기자리": {"rank": 7, "advice": "주변 사람의 조언을 귀담아 들으세요.", "fortune": "작은 행운이 찾아올 수 있습니다."},
    "양자리": {"rank": 1, "advice": "자신감을 가지면 좋은 결과가 있습니다.", "fortune": "모든 일이 순조롭게 풀릴 거예요."},
    "황소자리": {"rank": 10, "advice": "지출을 조심하세요.", "fortune": "금전운이 약간 불안정할 수 있습니다."},
    "쌍둥이자리": {"rank": 5, "advice": "친구와의 대화에서 힌트를 얻으세요.", "fortune": "소통이 행운을 부릅니다."},
    "게자리": {"rank": 8, "advice": "휴식이 필요해요.", "fortune": "건강에 신경 쓰면 좋은 하루입니다."},
    "사자자리": {"rank": 2, "advice": "리더십을 발휘해보세요.", "fortune": "주변의 기대를 한 몸에 받을 수 있습니다."},
    "처녀자리": {"rank": 12, "advice": "너무 완벽하려 하지 마세요.", "fortune": "실수도 경험입니다."},
    "천칭자리": {"rank": 6, "advice": "균형을 잘 맞추세요.", "fortune": "작은 선택이 큰 변화를 만듭니다."},
    "전갈자리": {"rank": 9, "advice": "감정 조절이 필요해요.", "fortune": "감정에 휘둘리지 않도록 주의하세요."},
    "사수자리": {"rank": 4, "advice": "도전을 두려워하지 마세요.", "fortune": "새로운 기회가 찾아옵니다."},
    "염소자리": {"rank": 11, "advice": "계획을 재점검하세요.", "fortune": "예상치 못한 변수가 생길 수 있습니다."},
}

# 별자리 버튼 한 줄에 4개씩
cols = st.columns(4)
selected = None
for i, zodiac in enumerate(zodiacs):
    if cols[i % 4].button(zodiac):
        selected = zodiac

if selected:
    data = horoscopes[selected]
    st.subheader(f"{selected}의 오늘의 운세")
    st.markdown(f"**오늘의 순위:** {data['rank']}위")
    st.markdown(f"**조언:** {data['advice']}")
    st.info(data['fortune'])
