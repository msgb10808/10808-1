import streamlit as st

# 1. 앱 제목 설정
st.title("🌌 행성별 내 몸무게 계산기")
st.write("지구, 달, 화성, 목성 중 하나를 선택하고 체중을 입력하면 해당 행성에서의 체중을 계산해 줍니다.")

# 2. 데이터 정의 (달의 중력 오타 0,17 -> 0.17 수정)
planets = ['지구', '달', '화성', '목성']
gravities = [1.0, 0.17, 0.38, 2.34]

# 3. 스트림릿 컴포넌트를 이용한 사용자 입력
# 3-1. 행성 선택 (selectbox)
choice_planet = st.selectbox("🪐 행성을 선택하세요:", planets)

# 3-2. 체중 입력 (number_input을 사용하면 문자열이 아닌 숫자로 바로 받습니다)
weight = st.number_input("⚖️ 현재 체중을 입력하세요 (kg):", min_value=0.0, value=60.0, step=0.1)

# 4. 선택한 행성의 중력 값 가져오기
# 선택한 행성의 인덱스를 찾아 중력 리스트에 적용합니다.
planet_index = planets.index(choice_planet)
choice_gravity = gravities[planet_index]

# 5. 계산 및 결과 출력
if weight > 0:
    # 체중(숫자) * 중력 비율 계산
    new_weight = weight * choice_gravity
    
    st.markdown("---")
    st.subheader(f"📊 계산 결과")
    st.write(f"선택하신 행성 **{choice_planet}**의 중력 비율은 지구의 **{choice_gravity}배**입니다.")
    st.info(f"**{choice_planet}**에서 당신의 몸무게는 약 **{new_weight:.2f} kg**이 됩니다! 🚀")
else:
    st.warning("체중은 0보다 커야 합니다. 올바른 체중을 입력해주세요.")