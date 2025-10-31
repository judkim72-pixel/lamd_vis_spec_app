
import json
import math
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="LAMD Left Panel — Visualization Spec", layout="wide")

def hr():
    st.markdown("<hr>", unsafe_allow_html=True)

def table(data, use_index=False):
    st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=(not use_index))

st.title("시각화 스펙 (Visualization Spec) — LAMD Left Graphic Panel")
st.caption("요청 기준: 한글+영문 병기, FHD 1920×1080 @ 27\", 붉은 경보색 지양, 전체 스크롤 허용")

st.subheader("0) 범위·전제 (Scope & Assumptions)")
scope = [
    ["화면 범위(Screen Scope)", "좌측 그래픽 패널만 (Left Graphic Panel Only)"],
    ["해상도(Resolution)", "FHD 1920×1080 @ 27\" (100% 배율)"],
    ["색상 정책(Color Policy)", "붉은 경보색 지양, 경보는 Amber/Orange로 대체"],
    ["데이터 소스(Data Source)", "DC 확정본(트랙/레이더/KPI 실시간 값)"],
    ["성능 목표(Perf Budget)", "FPS ≥ 30, lag_ms ≤ 500 유지, 초과 시 LOD/롤백"]
]
table(scope, use_index=False)

hr()

st.subheader("1) 레이아웃 그리드 (Layout Grid)")
layout_rows = [
    ["안전 여백(Safe Margin)", "좌/우/상/하 24 px"],
    ["Z1 메인 캔버스(Main Canvas)", "x=24, y=24, w=1472, h=1032"],
    ["Z2 레이어 제어(Layer Controls)", "x=1512, y=24, w=384, h=296"],
    ["Z3 KPI 미니뷰(KPI Mini-View)", "x=1512, y=332, w=384, h=200"],
    ["Z4 범례/눈금(Legend & Scale)", "x=1512, y=540, w=384, h=232"],
    ["Z5 시스템 상태바(System Status Bar)", "x=1512, y=780, w=384, h=276"],
    ["배경(Background)", "#0B1220 → #0D1526 상단→하단 미세 그라데이션(설명용 텍스트)"]
]
table(layout_rows)

hr()

st.subheader("2) 컬러·타이포 (Color & Typography)")
color_typo = [
    ["기본 텍스트(Primary Text)", "#E5E7EB"],
    ["보조 텍스트(Secondary)", "#94A3B8"],
    ["선(Stroke)", "#2A3347"],
    ["그리드 라인(Grid Minor/Major)", "#1C2436 / #2C3750 (40% 투명)"],
    ["포커스 포인트(Accent)", "#5EEAD4"],
    ["정상(OK)", "#34D399"],
    ["주의(Caution)", "#FBBF24"],
    ["경고(Alert)", "#F59E0B"],
    ["KPI 배지 배경(OK/주의/경고)", "#063E36 / #3B2A06 / #3A2204"],
    ["폰트(Font)", "Noto Sans KR / Inter (권장), 기본 Arial로 대체 가능"]
]
table(color_typo)

hr()

st.subheader("3) 심볼·레이어 (Symbology & Layers)")
st.markdown("- **트랙 심볼(Track Symbols)** — [EDL: TRK-SYMB]")
st.markdown("  - Hostile: #F59E0B, Unknown: #A78BFA, Friendly: #60A5FA")
st.markdown("  - 고도 바: 10–40 px(고도 정규화), 라벨 12px/600 (그림자 1px #000 40%)")
st.markdown("- **모션 트레일(Motion Trails)** — [EDL: TRK-TRAIL]")
st.markdown("  - 최근 6–12초, 시간 감쇠 0.6→0.1, 곡률 보정(Catmull-Rom)")
st.markdown("- **FOV/교전대역(FOV & Engagement Bands)** — [EDL: FOV-BAND]")
st.markdown("  - FOV: 2.5D 채움, 테두리 1px #2C3750 / 교전대역: 3단계 동심 밴드")
st.markdown("- **레이어 토글/LOD(Layer Toggles & LOD)** — [EDL: LYR-CTRL]")
st.markdown("  - 2D/2.5D, Trail, FOV, LOD(1–5) / LOD별 생략 규칙 정의")

hr()

st.subheader("4) 좌표·눈금 (Grid & Scales) — [EDL: GRID-SCL]")
grid_rows = [
    ["거리/고도(Grid)", "주눈금 100px, 부눈금 25px, 라벨 11px"],
    ["단위(Units)", "km / m (우측 하단 축 범례)"],
    ["지형 높이(있다면)", "등고선 #203048 (30%), 50m 간격"]
]
table(grid_rows)

hr()

st.subheader("5) KPI 미니뷰 (KPI Mini-View) — [EDL: KPI-BADGE]")
st.markdown("- 위치: Z3 내부 3열 (TSA / FPS / 오연결률)")
st.markdown("- 크기: 배지 112×48 px, 코너 8px, 패딩 12px")
st.markdown("- 표기: 라벨 11px/600, 값 18px/700")

import matplotlib.pyplot as plt
def draw_threshold_demo(values, title, thresholds):
    fig, ax = plt.subplots()
    ax.plot(values)
    ax.set_title(title)
    ax.set_xlabel("t")
    ax.set_ylabel("value")
    for name, val in thresholds.items():
        ax.axhline(val, linestyle="--")
        ax.text(0.02, val, f"{name}: {val}", va="bottom")
    st.pyplot(fig)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**TSA(Track Situational Awareness)**")
    st.markdown("Low 0–59, Medium 60–79, High 80–100")
    draw_threshold_demo([30,45,60,70,85,90,78,65], "TSA demo", {"Low/High boundary":60, "High threshold":80})
with col2:
    st.markdown("**FPS**")
    st.markdown("OK ≥30 / Caution 20–29 / Alert ≤19")
    draw_threshold_demo([28,30,32,18,22,35,33], "FPS demo", {"OK threshold":30, "Alert":19})
with col3:
    st.markdown("**오연결률(Misassociation Rate)**")
    st.markdown("OK <1% / Caution 1–3% / Alert >3%")
    draw_threshold_demo([0.5, 2.0, 3.2, 0.8, 1.1, 2.5, 4.1], "Misassoc demo", {"OK":1.0, "Alert":3.0})

hr()

st.subheader("6) 시스템 상태바 (System Status Bar) — [EDL: SYS-STAT]")
sys_rows = [
    ["항목", "FPS, lag_ms, 롤백 상태(2D/2.5D), 렌더 큐(옵션), 패킷 손실율(옵션)"],
    ["레이아웃", "2열 카드(176×64 px), 아이콘 16px"],
    ["상태 규칙(lag_ms)", "OK ≤500 / Caution 501–800 / Alert >800"],
    ["자동 롤백", "lag_ms >800 5초 또는 FPS ≤19 3초 → 2D 롤백(5초 유지 후 복귀 재시도)"]
]
table(sys_rows)

hr()

st.subheader("7) 인터랙션·애니메이션 (Interactions & Motion)")
interact_rows = [
    ["하이라이트", "외곽선 +1px, 120ms"],
    ["선택(Select)", "외곽선 2px, 내부 Fill 12%, 160ms"],
    ["트레일 드로잉", "새 포인트 연결 80ms 페이드"],
    ["KPI 변화", "배지 200ms 컬러 트랜지션, 값 카운트업 240ms"],
    ["카메라 패닝", "관성 240ms cubic-bezier(0.2,0.8,0.2,1)"],
    ["줌", "1.0–2.0, 120ms 단계 스냅"]
]
table(interact_rows)

hr()

st.subheader("8) 접근성·가독성 (A11y & Readability)")
a11y_rows = [
    ["최소 대비", "WCAG AA 4.5:1 이상"],
    ["시력 피로도", "깜빡임 금지, 경보는 색+아이콘+텍스트 병기"],
    ["색각이상 모드", "경보는 오렌지, 정상/우호 청록/청색"]
]
table(a11y_rows)

hr()

st.subheader("9) 데이터 바인딩 (Data Binding) — [DC 매핑]")
dc_rows = [
    ["트랙(Track)", "track_id, pos(x,y,z), vel, course, iff, threat_class → 심볼/고도바/라벨"],
    ["센서(FOV)", "sensor_id, pose, fov_angle, range → FOV 콘 구조/각도"],
    ["KPI", "fps, lag_ms, tsa_score, misassoc_rate → Z3/Z5/LOD/롤백 트리거"],
    ["시간 동기(Timebase)", "t_epoch_ms → 트레일 감쇠·애니 기준"]
]
table(dc_rows)

hr()

st.subheader("10) 상태머신·의사결정 (State Machine & Rules)")
lod_rules = [
    ["내려감", "FPS <30 2초 지속 → LOD –1 (최저 1)"],
    ["올라감", "FPS ≥30 3초 지속 → LOD +1 (최대 5)"]
]
table(lod_rules)

rollback_rules = [
    ["진입", "lag_ms >800 5초 또는 FPS ≤19 3초 → 2D 롤백"],
    ["복귀", "lag_ms ≤500 3초 & FPS ≥30 3초 → 원상 복귀"]
]
table(rollback_rules)

alert_rows = [
    ["전환 효과", "상태 전환 200ms 컬러 트랜지션 + 아이콘 변화(텍스트로 표기)"]
]
table(alert_rows)

fig1, ax1 = plt.subplots()
ax1.plot([0,1,2,3,4], [5,4,3,4,5])
ax1.set_title("Auto-LOD schematic (illustrative)")
ax1.set_xlabel("time")
ax1.set_ylabel("LOD")
st.pyplot(fig1)

fig2, ax2 = plt.subplots()
ax2.step([0,1,2,3,4,5],[0,0,1,1,0,0])
ax2.set_title("Auto Rollback enter/exit (illustrative)")
ax2.set_xlabel("time")
ax2.set_ylabel("rollback_state")
st.pyplot(fig2)

hr()

st.subheader("11) 성능 예산 (Performance Budget)")
perf_rows = [
    ["프레임 타깃", "30–60 FPS"],
    ["드로우콜(최대)", "Z1 2D 레이어 3000 이하, 트랙 심볼 800개 이하"],
    ["트레일 샘플/트랙", "최대 12 포인트(1초 1포인트)"],
    ["텍스트 갱신 주기", "10Hz (값 변화 없으면 스킵)"]
]
table(perf_rows)

hr()

st.subheader("12) 텔레메트리·로그 (Telemetry & Logging)")
log_rows = [
    ["이벤트", "kpi_threshold_crossed, auto_lod_change, auto_rollback_enter/exit, layer_toggle"],
    ["필드", "ts, operator_id, screen_id, old->new, reason"],
    ["보관", "30일, PII 없음"]
]
table(log_rows)

hr()

st.subheader("13) 산출 자산 (Deliverables)")
deliver_rows = [
    ["디자인 토큰", "색/폰트/라인/라운드 값 JSON & SCSS"],
    ["아이콘 세트", "16/24/32 px SVG (선 1.5px)"],
    ["그리드/라인 프리셋", "SVG 스프라이트(런타임 캐시)"],
    ["샘플 데이터", "Playback JSON (60초 더미 시퀀스)"]
]
table(deliver_rows)

hr()

st.subheader("14) QA 체크리스트 (QA Checklist)")
qa_items = [
    "FPS ≥30에서 LOD5 유지, 60초 스트레스 테스트 통과",
    "lag_ms=900ms 6초 시 2D 롤백 트리거 확인",
    "misassoc_rate=3.5% 입력 시 배지 Alert 전환",
    "색각이상 모드에서 경보/정상 구분 가능(아이콘·텍스트 병기)",
    "확대/축소 시 눈금 라벨 겹침 방지, 최소 글자 11px"
]
st.dataframe(pd.DataFrame({"검증 항목(Check)": qa_items}), use_container_width=True, hide_index=True)

hr()

st.subheader("15) 핸드오프 가이드 (Handoff Guide)")
handoff_rows = [
    ["좌표계", "우상단 원점(스크린), Z(고도)는 정규화로 고도바 환산"],
    ["단위 변환", "DC 원 단위 사용, 스케일러 토큰화"],
    ["컴포넌트 ID", "EDL 키 1:1 (TRK-SYMB/ALT-BAR/FOV-BAND/KPI-BADGE/SYS-STAT/...)"],
    ["이벤트 명명", "FS의 UF/EF 식별자 사용 (예: UF-01, EF-01)"]
]
table(handoff_rows)

hr()

st.subheader("부록) 상태색 매핑표 (State → Color Tokens)")
tokens = [
    ("state.ok.color", "#34D399"),
    ("state.caution.color", "#FBBF24"),
    ("state.alert.color", "#F59E0B"),
    ("accent.primary", "#5EEAD4"),
    ("text.primary", "#E5E7EB"),
    ("text.muted", "#94A3B8"),
    ("stroke.default", "#2A3347"),
    ("grid.major", "#2C3750 (40%)"),
    ("grid.minor", "#1C2436 (40%)")
]
table(tokens)

st.success("모든 스펙 섹션을 한 페이지에 수록했습니다. 표/그래프는 참고용 시각화이며, 실제 렌더러와 색상 매핑은 개발 시 토큰으로 일원화하세요.")
