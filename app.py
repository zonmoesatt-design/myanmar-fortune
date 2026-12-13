import datetime

import streamlit as st
from burmesedate import burmesedate


# -----------------------------
# Myanmar fortune calculation data
# Preserved from the original desktop application.
# -----------------------------
MAHARBOTE_NAMES = ["ဘင်္ဂ", "မရဏ", "အထွန်း", "သိုက်", "ရာဇ", "ပုတိ", "အဓိပတိ"]
MAHARBOTE_SEQUENCE = [1, 4, 7, 3, 6, 2, 5]

EXPLANATIONS = {
    "ဘင်္ဂ": """ဘင်္ဂဖွားသည် စေတနာကောင်းပြီး ဇွဲ၊ လုံ့လ၊ ဝီရိယရှိသူဖြစ်သည်။
ဆုံးဖြတ်ချက်ခိုင်မာသော်လည်း ခေါင်းမာပြီး စကားပြောပြတ်သားတတ်သည်။
မိတ်ဆွေများအပေါ် ခင်မင်ကူညီတတ်သော်လည်း အယုံမလွယ်သင့်ပါ။
ငယ်စဉ်ကံနည်းပြီး ဒုတိယ၊ တတိယအရွယ်တွင် အောင်မြင်မှုရတတ်သည်။
သူတစ်ပါးကို အားမကိုးဘဲ ကိုယ်ပိုင်အစွမ်းအစဖြင့် ကြိုးစားပါက အောင်မြင်နိုင်သည်။""",
    "မရဏ": """မရဏဖွားသည် စိတ်ဓာတ်ပြင်းထန်ပြီး ထက်မြက်ကာ အမှန်တရားကို မြတ်နိုးသူဖြစ်သည်။
စိတ်မြန်၊ စိတ်အပြောင်းအလဲမြန်ပြီး အလုပ်တစ်ခုကို ရေရှည်စွဲမြဲစွာလုပ်ရန် အားနည်းတတ်သည်။
လောကဓံကို ကြံ့ကြံ့ခံနိုင်ပြီး အခက်အခဲကြားမှ အခွင့်အရေးနှင့် အောင်မြင်မှုကို ရှာဖွေနိုင်သူဖြစ်သည်။
ငယ်စဉ်ဘဝ ပင်ပန်းမှုများသော်လည်း ဇာတိအဝေးတွင် အောင်မြင်နိုင်ပြီး အသက်ကြီးလာလေ ကံကောင်းလေဖြစ်သည်။
ဆုံးဖြတ်ချက်ပြတ်သားမှု၊ စိတ်ရှည်မှုနှင့် ကိုယ့်ကိုယ်ကို ထိန်းသိမ်းနိုင်မှုတို့ကို လေ့ကျင့်ပါက ပိုမိုအောင်မြင်နိုင်သည်။""",
    "အထွန်း": """အထွန်းဖွားသည် ကိုယ်ကျင့်သိက္ခာကို အလေးထားပြီး ရိုးသားတည်ကြည်ကာ တာဝန်ကျေပွန်သူဖြစ်သည်။
အလုပ်ကို စေ့စပ်သေချာစွာ လုပ်ကိုင်တတ်ပြီး ဇွဲ၊ ဝီရိယနှင့် စိတ်ရှည်မှုကြောင့် ကြိုးစားသလောက် အောင်မြင်နိုင်သူဖြစ်သည်။
စိတ်ကောင်းစေတနာကောင်းရှိပြီး သူတစ်ပါးကို ကူညီတတ်သော်လည်း ပွင့်လင်းစွာပြောဆိုတတ်ခြင်းကြောင့် မိတ်ဆွေအပေါင်းအသင်းနှင့် အဆင်မပြေမှုများ ရှိတတ်သည်။
အပေါင်းအသင်း၊ ပျော်ပွဲရွှင်ပွဲနှင့် ခရီးသွားခြင်းကို ဝါသနာပါသော်လည်း သားသမီးရေးရာတွင် စိတ်ပူပန်မှုများတတ်သည်။
အစပိုင်းတွင် အခက်အခဲကို စိုးရိမ်တတ်သော်လည်း ဇွဲရှိရှိ ကြိုးစားပါက ဘဝတိုးတက်အောင်မြင်နိုင်သူဖြစ်သည်။""",
    "သိုက်": """သိုက်ဖွားသည် လက်တွေ့ကျကျ အလုပ်လုပ်တတ်ပြီး စည်းကမ်းရှိကာ စိတ်ရှည်သည်းခံနိုင်သူဖြစ်သည်။
အလုပ်ကြိုးစားသော်လည်း အောင်မြင်မှုနှင့် ငွေကြေးအကျိုးအမြတ်ရရှိရန် အချိန်ပိုယူရတတ်ပြီး မိသားစုနှင့် ကျန်းမာရေးအတွက် ငွေကုန်တတ်သည်။
စိတ်ကောင်းရှိပြီး ပေါင်းသင်းဆက်ဆံရေးကောင်းသော်လည်း အယုံလွယ်ခြင်း၊ စိတ်အပြောင်းအလဲမြန်ခြင်းနှင့် ဆုံးဖြတ်ချက်မပြတ်သားခြင်းတို့ အားနည်းချက်ရှိသည်။
နှုတ်မှုရေးရာနှင့် အနုပညာလုပ်ငန်းများတွင် အောင်မြင်နိုင်ပြီး ပွင့်ပွင့်လင်းလင်း ပြောဆိုတတ်သူဖြစ်သည်။
စိတ်ကူးယဉ်မှုထက် လက်တွေ့အကောင်အထည်ဖော်မှုကို ဦးစားပေးပါက ဘဝအောင်မြင်တိုးတက်နိုင်သူဖြစ်သည်။""",
    "ရာဇ": """ရာဇဖွားသည် စိတ်ထားကောင်း၊ စေတနာကြီးမားပြီး ရိုးသားတည်ကြည်သူဖြစ်သည်။
သူတစ်ပါးကို အားပေးကူညီတတ်သော်လည်း ပျင်းရိခြင်း၊ အချိန်ဆွဲခြင်းနှင့် စိတ်မငြိမ်ခြင်းတို့ အားနည်းချက်ရှိသည်။
မိမိဝါသနာပါသောအလုပ်တွင် ဇွဲလုံ့လကြီးမားပြီး ရည်မှန်းချက်ထားကြိုးစားပါက အောင်မြင်နိုင်သူဖြစ်သည်။
ငွေကြေးကံကောင်းသော်လည်း စုဆောင်းလိုက် သုံးစွဲလိုက်ဖြစ်တတ်ပြီး မာနနှင့် ကိုယ့်ဂုဏ်သိက္ခာကို အလေးထားသူဖြစ်သည်။
အိမ်ထောင်ရေးတွင် အလျင်စလိုမဆုံးဖြတ်သင့်ဘဲ သေချာစွာရွေးချယ်ပါက ဘဝတည်ငြိမ်အေးချမ်းနိုင်သည်။""",
    "ပုတိ": """ပုတိဖွားသည် လက်တွေ့ကျပြီး စည်းကမ်းရှိကာ ကတိတည်၍ တာဝန်ယူတတ်သူဖြစ်သည်။
ရဲရင့်ပြတ်သားပြီး ဦးဆောင်နိုင်သော်လည်း ဒေါသကြီးခြင်းနှင့် စိတ်အပြောင်းအလဲမြန်ခြင်းကို ထိန်းချုပ်သင့်သည်။
ဘဝတွင် အတက်အကျနှင့် အပြောင်းအလဲများ ကြုံရတတ်သော်လည်း အခက်အခဲများကို ကျော်လွှားနိုင်သူဖြစ်သည်။
ငွေကြေးဝင်လွယ်သော်လည်း စုဆောင်းမှုအားနည်းပြီး ပတ်ဝန်းကျင်ကောင်း၏ အထောက်အပံ့ဖြင့် အောင်မြင်နိုင်သည်။
ဒုတိယအရွယ်တွင် အောင်မြင်ကျော်ကြားနိုင်ပြီး အိမ်ထောင်ဘက်ကောင်း ရတတ်သော်လည်း သားသမီးအကျိုးကိုမူ မခံစားရတတ်ပါ။""",
    "အဓိပတိ": """အဓိပတိဖွားသည် ရဲရင့်ပြတ်သားပြီး ဉာဏ်ရည်ထက်မြက်ကာ ခေါင်းဆောင်လိုစိတ်နှင့် တီထွင်ဖန်တီးနိုင်စွမ်းရှိသူဖြစ်သည်။
စကားပြောကောင်း၊ စည်းရုံးရေးကောင်းပြီး စီးပွားရေးနှင့် အနုပညာလုပ်ငန်းများတွင် အောင်မြင်နိုင်သည်။
စိတ်အပြောင်းအလဲမြန်ပြီး အလုပ်တစ်ခုကို အဆုံးထိဇွဲရှိရှိလုပ်ဆောင်ရန် အားနည်းတတ်သည်။
ငွေကြေးဝင်သော်လည်း သနားအားနာ၍ ချေးငှားပေးခြင်းနှင့် အများအကျိုးအတွက် သုံးစွဲခြင်းကြောင့် စုဆောင်းရန်ခက်ခဲတတ်သည်။
အောင်မြင်လိုပါက ဇွဲ၊ ဝီရိယတိုးမြှင့်ပြီး ကိုယ်ကျိုးနှင့် အများအကျိုးကို မျှတစွာလုပ်ဆောင်သင့်သည်။""",
    "နတ်နက္ခတ်၊": """နတ်နက္ခတ်ဖွားသည် စိတ်ထားကောင်းပြီး စေတနာပြည့်ဝကာ စာပေနှင့် အနုပညာကို ဝါသနာပါသူဖြစ်သည်။
သိမ်မွေ့အေးချမ်းစွာ နေထိုင်တတ်ပြီး ဘာသာတရားကို ကြည်ညိုလေးစားသူဖြစ်သည်။
နည်းနည်းနှင့် ကောင်းကောင်းမွန်မွန် နေထိုင်တတ်သော်လည်း အသုံးအစွဲကြီးတတ်သည်။
ဂုဏ်သိက္ခာကို တန်ဖိုးထားပြီး ဥပဒေစည်းကမ်းများကို လေးစားလိုက်နာသူဖြစ်သည်။
အခွင့်အရေးကောင်းများ ရရှိတတ်သော်လည်း ဒေါသကြီးလာပါက မိမိစိတ်ကို ထိန်းချုပ်ရန် ခက်ခဲတတ်သည်။""",
    "လူနက္ခတ်၊": """လူနက္ခတ်ဖွားသည် ဘာသာတရားကို ယုံကြည်လေးစားပြီး ရဲစွမ်းသတ္တိနှင့် ခေါင်းဆောင်နိုင်စွမ်းရှိသူဖြစ်သည်။
သူတစ်ပါးကို ဖေးမကူညီတတ်သော်လည်း မိမိစိတ်တိုင်းကျ လွတ်လပ်စွာ နေထိုင်လိုသူဖြစ်သည်။
သနားကြင်နာတတ်ပြီး အားနာတတ်သော်လည်း မကျေနပ်ချက်များကို စိတ်ထဲထားတတ်သည်။
ဇိမ်ခံခြင်း၊ အပျော်အပါးနှင့် လောင်းကစားများကို ဝါသနာပါနိုင်သည်။
မိမိအပေါ် မကောင်းပြုသူကို ပြန်လည်တုံ့ပြန်တတ်ပြီး လူမှုရေးလုပ်ငန်းများတွင် စိတ်ဝင်စားသူဖြစ်သည်။""",
    "ဘီလူးနက္ခတ်၊": """ဘီလူးနက္ခတ်ဖွားသည် ဒေါသကြီးပြီး စိတ်တိုလွယ်ကာ မာန်မာနနှင့် အငြိုးအတေးထားတတ်သူဖြစ်သည်။
စိတ်ပူပန်လွယ်ပြီး တစ်ခါတစ်ရံ ဇွတ်တရွတ်နှင့် မိုက်ရူးရဲဆန်စွာ ပြုမူတတ်သည်။
ဆွေမျိုးမိသားစုနှင့် အသိုင်းအဝိုင်းကြားတွင် ချစ်ကြောက်ရိုသေမှုကို ခံရတတ်သည်။
ဉာဏ်ရည်ထက်မြက်ပြီး နေရာကောင်းရတတ်သလို သီချင်းဆိုခြင်းအပါအဝင် အနုပညာလုပ်ငန်းများတွင် ထူးချွန်နိုင်သည်။
စိတ်ကောင်းဝင်လျှင် အလွန်အေးချမ်းသော်လည်း စိတ်ဆိုးလျှင် ပြင်းထန်တတ်ပြီး မကောင်းသူများကို အနိုင်ယူနိုင်သူဖြစ်သည်။""",
    "အိမ်ထောင်ဖက်": "ဦးသာ၊ စိန်ပန်း၊ ဒန်းလှကိုရှာ ဟူသော စာချိုးအရ နေ့နံတွက်၍ ယူထားခြင်းသာ ဖြစ်ပါသည်။ ဓမ္မ၊ သောက၊ အင်းဝ၊ ရာဇာ ဟူသော မပေါင်းအပ်သော အဟောကို ချန်ခဲ့ပါသည်။",
}

WEEKDAY_TO_NUMBER_AND_MATE = {
    "Sunday": (1, "သောကြာ"),
    "Monday": (2, "စနေ"),
    "Tuesday": (3, "ကြာသပတေး"),
    "Wednesday": (4, "စနေ"),
    "Thursday": (5, "အင်္ဂါ"),
    "Friday": (6, "တနင်္ဂနွေ"),
    "Saturday": (7, "ဗုဒ္ဓဟူး"),
}

WEEKDAYS = list(WEEKDAY_TO_NUMBER_AND_MATE.keys())


def calculate_fortune(date_text: str, birthday: str) -> dict:
    """Run the original application's calculation rules."""
    try:
        birth_date = datetime.datetime.strptime(date_text.strip(), "%d/%m/%Y")
    except ValueError as exc:
        raise ValueError("မွေးသက္ကရာဇ်ကို DD/MM/YYYY ပုံစံဖြင့် ထည့်ပါ။ ဥပမာ 15/08/1995") from exc

    # Convert Gregorian date to Myanmar year, using the same library as the desktop app.
    myanmar_date = burmesedate(
        birth_date.year,
        birth_date.month,
        birth_date.day,
    )
    myanmar_year = int(myanmar_date.burmese_year_eng)

    # Original Maharbote calculation.
    remainder = myanmar_year % 7
    if remainder == 0:
        remainder = 7

    index = MAHARBOTE_SEQUENCE.index(remainder)
    rotated_sequence = MAHARBOTE_SEQUENCE[index:] + MAHARBOTE_SEQUENCE[:index]

    # Original Nakhat calculation.
    nakhat_remainder = myanmar_year % 3
    if nakhat_remainder == 1:
        nakhat = "နတ်နက္ခတ်၊"
    elif nakhat_remainder == 2:
        nakhat = "လူနက္ခတ်၊"
    else:
        nakhat = "ဘီလူးနက္ခတ်၊"

    # Keep the original separate weekday selection.
    if birthday not in WEEKDAY_TO_NUMBER_AND_MATE:
        raise ValueError("မွေးနေ့ကို ရွေးချယ်ပါ။")
    weekday_number, mate = WEEKDAY_TO_NUMBER_AND_MATE[birthday]

    maharbote = ""
    for i in range(7):
        if weekday_number == rotated_sequence[i]:
            maharbote = MAHARBOTE_NAMES[i]
            break

    if not maharbote:
        raise ValueError("မွေးနေ့ကို ပြန်လည်ရွေးချယ်ပါ။")

    return {
        "myanmar_year": myanmar_year,
        "maharbote": maharbote,
        "nakhat": nakhat,
        "mate": mate,
    }


# -----------------------------
# Streamlit page
# -----------------------------
st.set_page_config(
    page_title="မြန်မာ့ဗေဒင်",
    page_icon="🔮",
    layout="centered",
)

st.markdown(
    """
    <style>
      .stApp { background: linear-gradient(180deg, #fbf7ef 0%, #f4eee2 100%); }
      .main .block-container { max-width: 760px; padding-top: 2.5rem; }
      h1, h2, h3, p, label, button { font-family: sans-serif; }
      .hero { text-align: center; padding: 1.2rem 0 0.5rem; }
      .hero h1 { color: #6f512b; font-size: 2.4rem; }
      .hero p { color: #6d6254; font-size: 1.05rem; }
      .result-card {
        background: rgba(255,255,255,.82); border: 1px solid #e6d9c4;
        border-radius: 18px; padding: 1.25rem; margin: .6rem 0;
      }
      .result-label { color: #80643e; font-size: .9rem; }
      .result-value { color: #352719; font-size: 1.35rem; font-weight: 700; }
      .small-note { color: #71685d; font-size: .9rem; text-align: center; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>မြန်မာ့ဗေဒင်</h1>
      <p>မွေးသက္ကရာဇ်အလိုက် မဟာဘုတ်နှင့် နက္ခတ် တွက်ချက်ရန်</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

with st.form("fortune_form"):
    birthdate = st.text_input(
        "မွေးသက္ကရာဇ် (DD/MM/YYYY)",
        placeholder="ဥပမာ - 15/08/1995",
        help="ရက်/လ/နှစ် ပုံစံဖြင့် ထည့်ပါ။",
    )
    birthday = st.selectbox(
        "မွေးနေ့",
        WEEKDAYS,
        format_func=lambda day: {
            "Sunday": "တနင်္ဂနွေ (Sunday)",
            "Monday": "တနင်္လာ (Monday)",
            "Tuesday": "အင်္ဂါ (Tuesday)",
            "Wednesday": "ဗုဒ္ဓဟူး (Wednesday)",
            "Thursday": "ကြာသပတေး (Thursday)",
            "Friday": "သောကြာ (Friday)",
            "Saturday": "စနေ (Saturday)",
        }[day],
    )
    submitted = st.form_submit_button("တွက်ချက်မည်", use_container_width=True)

if submitted:
    try:
        result = calculate_fortune(birthdate, birthday)
        st.session_state["fortune_result"] = result
        st.session_state["fortune_error"] = None
    except Exception as exc:
        st.session_state["fortune_result"] = None
        st.session_state["fortune_error"] = str(exc)

if st.session_state.get("fortune_error"):
    st.error(st.session_state["fortune_error"])

result = st.session_state.get("fortune_result")
if result:
    st.markdown("## သင့်မွေးဇာတာ")
    st.markdown(
        f"""
        <div class="result-card">
          <div class="result-label">မြန်မာသက္ကရာဇ်</div>
          <div class="result-value">{result['myanmar_year']} ခုနှစ်</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="result-card">
          <div class="result-label">မဟာဘုတ်</div>
          <div class="result-value">{result['maharbote']} ဖွား</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.expander(f"{result['maharbote']} အကြောင်း ဖတ်ရန်"):
        st.write(EXPLANATIONS.get(result["maharbote"], "အချက်အလက် မရှိသေးပါ။"))

    st.markdown(
        f"""
        <div class="result-card">
          <div class="result-label">နက္ခတ်</div>
          <div class="result-value">{result['nakhat']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.expander(f"{result['nakhat']} အကြောင်း ဖတ်ရန်"):
        st.write(EXPLANATIONS.get(result["nakhat"], "အချက်အလက် မရှိသေးပါ။"))

    st.markdown(
        f"""
        <div class="result-card">
          <div class="result-label">မဟာဘုတ်အရ သင့်အိမ်ထောင်ဖက်</div>
          <div class="result-value">{result['mate']} နေ့ဖွား</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.expander("အိမ်ထောင်ဖက်အကြောင်း ဖတ်ရန်"):
        st.write(EXPLANATIONS["အိမ်ထောင်ဖက်"])

    st.info(
        "ဗေဒင်သည် ယုံကြည်မှုနှင့်သာ ဆိုင်၍ အမှန်တရားဟု မပြောနိုင်။ "
        "အမှားအယွင်း၊ အကျိုးအပြစ် ရှိနိုင်ပါသည်။"
    )

    if st.button("နောက်တစ်ကြိမ်တွက်ချက်မည်", use_container_width=True):
        st.session_state["fortune_result"] = None
        st.session_state["fortune_error"] = None
        st.rerun()

st.divider()
st.markdown(
    '<p class="small-note">မြန်မာ့ဗေဒင် · ကိုယ်ပိုင်တွက်ချက်မှုစနစ်</p>',
    unsafe_allow_html=True,
)
