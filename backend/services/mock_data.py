"""
Hand-crafted mock briefings for MedBridge demo mode.
Three sample documents x 8 languages of localized text.

Design: for each sample, the *structural* data (values, ranges, severity tags)
is language-independent. The *language* fields (summary, glossary definitions,
plain_explanations, questions, caregiver_*) are stored per-language.
"""

from typing import Dict, List, Any

SUPPORTED_LANGUAGES = ["en", "es", "zh", "hi", "ar", "fr", "tl", "vi"]

LANGUAGE_META = {
    "en": {"name": "English", "flag": "🇺🇸", "native": "English"},
    "es": {"name": "Spanish", "flag": "🇪🇸", "native": "Español"},
    "zh": {"name": "Mandarin", "flag": "🇨🇳", "native": "中文"},
    "hi": {"name": "Hindi", "flag": "🇮🇳", "native": "हिन्दी"},
    "ar": {"name": "Arabic", "flag": "🇸🇦", "native": "العربية"},
    "fr": {"name": "French", "flag": "🇫🇷", "native": "Français"},
    "tl": {"name": "Tagalog", "flag": "🇵🇭", "native": "Tagalog"},
    "vi": {"name": "Vietnamese", "flag": "🇻🇳", "native": "Tiếng Việt"},
}

READING_LEVEL = {
    "en": "6th grade",
    "es": "6.º grado",
    "zh": "六年级",
    "hi": "कक्षा 6",
    "ar": "الصف السادس",
    "fr": "6e (CM2)",
    "tl": "Grade 6",
    "vi": "Lớp 6",
}

# ---------- SAMPLE 1: LAB REPORT (Lipid Panel + CBC) ----------
LAB_EXTRACTED_TEXT = """MERCY CITY MEDICAL LAB — PATIENT REPORT
Patient: J. Rivera    DOB: 1971-03-14
Collected: 2026-04-02   Ordering: Dr. Patel
----------------------------------------
LIPID PANEL
 Total Cholesterol ............ 245 mg/dL   (<200)
 LDL Cholesterol .............. 160 mg/dL   (<100)
 HDL Cholesterol ..............  38 mg/dL   (>40)
 Triglycerides ................ 210 mg/dL   (<150)

COMPLETE BLOOD COUNT
 Hemoglobin ................... 11.8 g/dL   (12.0-16.0)
 White Blood Cells ............ 7.1 x10^9/L (4.0-11.0)
 Platelets .................... 240 x10^9/L (150-400)

METABOLIC
 Glucose (fasting) ............ 108 mg/dL   (70-99)
 Hemoglobin A1c ............... 5.9 %       (<5.7)
"""

LAB_KEY_VALUES_STRUCT = [
    {"term": "LDL cholesterol", "value": "160 mg/dL", "reference_range": "<100 mg/dL", "severity": "urgent"},
    {"term": "HDL cholesterol", "value": "38 mg/dL",  "reference_range": ">40 mg/dL",  "severity": "borderline"},
    {"term": "Triglycerides",   "value": "210 mg/dL", "reference_range": "<150 mg/dL", "severity": "urgent"},
    {"term": "Total cholesterol","value": "245 mg/dL","reference_range": "<200 mg/dL", "severity": "urgent"},
    {"term": "Hemoglobin",      "value": "11.8 g/dL", "reference_range": "12.0-16.0 g/dL", "severity": "borderline"},
    {"term": "Fasting glucose", "value": "108 mg/dL", "reference_range": "70-99 mg/dL", "severity": "borderline"},
    {"term": "Hemoglobin A1c",  "value": "5.9 %",     "reference_range": "<5.7 %",     "severity": "borderline"},
    {"term": "Platelets",       "value": "240 x10⁹/L","reference_range": "150-400 x10⁹/L","severity": "normal"},
]

LAB_GLOSSARY_TERMS = ["LDL cholesterol", "HDL cholesterol", "Triglycerides", "Hemoglobin A1c", "Hemoglobin"]

# ---------- SAMPLE 2: HOSPITAL DISCHARGE ----------
DISCHARGE_EXTRACTED_TEXT = """ST. FRANCIS HOSPITAL — DISCHARGE SUMMARY
Patient: E. Nguyen   MRN: 44820
Admit: 2026-03-28   Discharge: 2026-04-01
Attending: Dr. Okafor
----------------------------------------
PRIMARY DIAGNOSIS
 Community-acquired pneumonia (right lower lobe)

SECONDARY
 Mild dehydration, resolved
 Hypertension (chronic, controlled)

HOSPITAL COURSE
 Patient presented with fever, cough, shortness of breath.
 Treated with IV ceftriaxone + azithromycin x 3 days,
 transitioned to oral amoxicillin-clavulanate.
 Oxygen saturation improved from 90% to 96% on room air.

DISCHARGE MEDICATIONS
 Amoxicillin-clavulanate 875 mg — twice daily x 5 days
 Albuterol inhaler — 2 puffs every 4 hours as needed
 Lisinopril 10 mg — continue daily

FOLLOW-UP
 Primary care in 7 days. Chest X-ray in 4 weeks.

RED FLAGS — RETURN IF:
 Fever > 101F, worsening breathing, chest pain, confusion.
"""

DISCHARGE_KEY_VALUES_STRUCT = [
    {"term": "Oxygen saturation (on discharge)", "value": "96 %", "reference_range": "≥95 %", "severity": "normal"},
    {"term": "Pneumonia (right lower lobe)", "value": "Diagnosed", "reference_range": "—", "severity": "urgent"},
    {"term": "Blood pressure (chronic)", "value": "Controlled", "reference_range": "<130/80", "severity": "normal"},
    {"term": "Antibiotic course remaining", "value": "5 days", "reference_range": "as prescribed", "severity": "borderline"},
    {"term": "Inhaler (albuterol)", "value": "As needed", "reference_range": "≤ every 4 h", "severity": "borderline"},
]

DISCHARGE_GLOSSARY_TERMS = ["Pneumonia", "Oxygen saturation", "Amoxicillin-clavulanate", "Lisinopril", "Albuterol"]

# ---------- SAMPLE 3: PRESCRIPTION ----------
RX_EXTRACTED_TEXT = """BROOKSIDE FAMILY CLINIC — PRESCRIPTION
Patient: M. Alvarez   DOB: 1958-07-22
Prescriber: Dr. Kim    Date: 2026-04-05
----------------------------------------
Rx 1: METFORMIN 500 MG
  Take 1 tablet by mouth twice daily with meals.
  Qty: 60 tablets   Refills: 3

Rx 2: ATORVASTATIN 20 MG
  Take 1 tablet by mouth at bedtime.
  Qty: 30 tablets   Refills: 3

Rx 3: ASPIRIN 81 MG
  Take 1 tablet by mouth daily.
  Qty: 90 tablets   Refills: 3

NOTES
 Avoid grapefruit juice with atorvastatin.
 Report muscle pain or unusual bleeding.
"""

RX_KEY_VALUES_STRUCT = [
    {"term": "Metformin 500 mg",    "value": "Twice daily",  "reference_range": "With meals",      "severity": "normal"},
    {"term": "Atorvastatin 20 mg",  "value": "Once nightly", "reference_range": "Avoid grapefruit","severity": "borderline"},
    {"term": "Aspirin 81 mg",       "value": "Once daily",   "reference_range": "Heart protection","severity": "normal"},
    {"term": "Bleeding/muscle pain","value": "Report it",    "reference_range": "Any occurrence",  "severity": "urgent"},
]

RX_GLOSSARY_TERMS = ["Metformin", "Atorvastatin", "Aspirin", "Statin", "Grapefruit interaction"]


# ====================================================================
# LANGUAGE-SPECIFIC TEXT BLOCKS
# Each sample has an entry keyed by language code with:
#   summary, glossary (dict term->definition), key_explanations (dict term->explanation),
#   questions (list), caregiver_summary, caregiver_priorities, caregiver_warnings
# ====================================================================

LAB_TEXT: Dict[str, Dict[str, Any]] = {
    "en": {
        "title": "Your lab results — lipid panel and blood count",
        "summary": (
            "Your recent blood test shows a few numbers that need attention. "
            "Your 'bad' cholesterol (LDL) is higher than it should be, and your triglycerides are high too. "
            "Your 'good' cholesterol (HDL) is a little low. Together, these three things can make it harder "
            "for your heart and blood vessels to stay healthy over time. Your blood sugar (A1c) is also a bit "
            "above normal, which means you are close to the pre-diabetes range. Your hemoglobin is a tiny bit "
            "low — this often means mild anemia. The good news: your platelets and white blood cells look fine. "
            "These numbers are a signal to make some changes and talk with your doctor — not a reason to panic."
        ),
        "glossary": {
            "LDL cholesterol": "The 'bad' cholesterol. When it is too high, fat can build up in your blood vessels and raise the risk of a heart attack or stroke.",
            "HDL cholesterol": "The 'good' cholesterol. It helps clean extra cholesterol out of your blood. Higher is better.",
            "Triglycerides": "A type of fat in your blood. High levels can come from too much sugar, alcohol, or simple carbs.",
            "Hemoglobin A1c": "A three-month average of your blood sugar. High A1c is a sign of diabetes or pre-diabetes.",
            "Hemoglobin": "The protein in red blood cells that carries oxygen. Low hemoglobin can make you feel tired.",
        },
        "key_explanations": {
            "LDL cholesterol": "This is your 'bad' cholesterol. Yours is higher than the healthy target.",
            "HDL cholesterol": "This is your 'good' cholesterol. Yours is a little below the healthy target.",
            "Triglycerides": "These are fats in your blood. Yours are higher than they should be.",
            "Total cholesterol": "This is the overall cholesterol in your blood. Yours is above the healthy range.",
            "Hemoglobin": "This measures oxygen-carrying protein in your blood. Yours is slightly low.",
            "Fasting glucose": "This is your blood sugar after not eating. Yours is a little high.",
            "Hemoglobin A1c": "This shows your average blood sugar over three months. Yours is close to pre-diabetes.",
            "Platelets": "These help your blood clot. Yours are in a healthy range.",
        },
        "questions": [
            "My LDL cholesterol is 160 — should I start a statin, or try diet and exercise first?",
            "My HDL is 38 — what specific changes can help raise it?",
            "My A1c is 5.9 — am I pre-diabetic, and should I start monitoring my sugar at home?",
            "My hemoglobin is 11.8 — should we check for iron deficiency or look for a cause?",
            "Should I see a dietitian, and can you refer me to one?",
            "What follow-up lab tests should I do, and how soon?",
            "Are any of my numbers urgent, or can I re-test in 3 months after lifestyle changes?",
        ],
        "caregiver_summary": (
            "Their lab results show high cholesterol and high blood fats, plus slightly high blood sugar. "
            "Nothing is an emergency, but these numbers raise the long-term risk of heart disease and diabetes. "
            "They may need to change their eating habits, move more, and possibly start medication."
        ),
        "caregiver_priorities": [
            "Book a follow-up with their primary doctor within the next 2 weeks.",
            "Help them cook meals with less fried food, sugar, and red meat.",
            "Encourage a 20-minute walk most days.",
        ],
        "caregiver_warnings": [
            "Chest pain, pressure, or pain going to the arm or jaw — call 911.",
            "Sudden weakness on one side, slurred speech, or confusion — call 911.",
            "Feeling very tired, pale, or short of breath with normal activity — call the doctor.",
        ],
    },
    "es": {
        "title": "Sus resultados de laboratorio — perfil de lípidos y hemograma",
        "summary": (
            "Su análisis de sangre muestra algunos valores que necesitan atención. "
            "Su colesterol 'malo' (LDL) está más alto de lo recomendado, y sus triglicéridos también están altos. "
            "Su colesterol 'bueno' (HDL) está un poco bajo. Juntos, estos tres factores pueden dificultar que su "
            "corazón y sus vasos sanguíneos se mantengan sanos con el tiempo. Su azúcar en sangre (A1c) también está "
            "levemente por encima de lo normal, cerca del rango de prediabetes. Su hemoglobina está un poquito baja, "
            "lo que suele indicar anemia leve. La buena noticia: sus plaquetas y glóbulos blancos se ven bien. "
            "Estos números son una señal para hacer cambios y hablar con su médico — no para alarmarse."
        ),
        "glossary": {
            "LDL cholesterol": "El colesterol 'malo'. Cuando está alto, la grasa se acumula en los vasos sanguíneos y aumenta el riesgo de infarto.",
            "HDL cholesterol": "El colesterol 'bueno'. Ayuda a limpiar el colesterol extra de la sangre. Cuanto más alto, mejor.",
            "Triglycerides": "Un tipo de grasa en la sangre. Niveles altos pueden venir de mucho azúcar, alcohol o carbohidratos simples.",
            "Hemoglobin A1c": "Un promedio de tres meses de su azúcar en sangre. A1c alta indica diabetes o prediabetes.",
            "Hemoglobin": "La proteína en los glóbulos rojos que lleva el oxígeno. Baja hemoglobina puede causar cansancio.",
        },
        "key_explanations": {
            "LDL cholesterol": "Este es su colesterol 'malo'. El suyo está más alto del objetivo saludable.",
            "HDL cholesterol": "Este es su colesterol 'bueno'. El suyo está un poco por debajo del objetivo.",
            "Triglycerides": "Son grasas en la sangre. Los suyos están más altos de lo que deberían.",
            "Total cholesterol": "Es el colesterol total en la sangre. El suyo está por encima del rango saludable.",
            "Hemoglobin": "Mide la proteína que lleva oxígeno. La suya está levemente baja.",
            "Fasting glucose": "Es el azúcar en sangre en ayunas. El suyo está un poco alto.",
            "Hemoglobin A1c": "Muestra el promedio de azúcar de tres meses. El suyo está cerca de prediabetes.",
            "Platelets": "Ayudan a coagular la sangre. Las suyas están en rango normal.",
        },
        "questions": [
            "Mi LDL es 160 — ¿debo empezar una estatina o probar primero dieta y ejercicio?",
            "Mi HDL es 38 — ¿qué cambios específicos pueden ayudar a subirlo?",
            "Mi A1c es 5.9 — ¿soy prediabético? ¿Debo medir mi azúcar en casa?",
            "Mi hemoglobina es 11.8 — ¿deberíamos revisar si tengo falta de hierro?",
            "¿Debería ver a un nutricionista? ¿Puede referirme a uno?",
            "¿Qué análisis de seguimiento debo hacer y en cuánto tiempo?",
            "¿Algún valor es urgente o puedo repetirlo en 3 meses después de cambios de estilo de vida?",
        ],
        "caregiver_summary": (
            "Sus resultados muestran colesterol alto y grasas altas en sangre, con azúcar levemente elevada. "
            "Nada es una emergencia, pero estos números aumentan el riesgo a largo plazo de problemas de corazón y diabetes. "
            "Posiblemente necesite cambiar su alimentación, moverse más y tal vez tomar medicación."
        ),
        "caregiver_priorities": [
            "Agende una cita de seguimiento con su médico en las próximas 2 semanas.",
            "Ayúdele a cocinar comidas con menos frituras, azúcar y carne roja.",
            "Anímele a caminar 20 minutos casi todos los días.",
        ],
        "caregiver_warnings": [
            "Dolor o presión en el pecho, o dolor hacia el brazo o la mandíbula — llame al 911.",
            "Debilidad súbita en un lado, habla mal articulada o confusión — llame al 911.",
            "Cansancio extremo, palidez o falta de aire con actividad normal — llame al médico.",
        ],
    },
    "zh": {
        "title": "您的化验结果 —— 血脂和血常规",
        "summary": (
            "您最近的血液检查有几项指标需要关注。您的“坏”胆固醇（LDL）高于正常值，甘油三酯也偏高。"
            "您的“好”胆固醇（HDL）略低。这三项加在一起，长期会让您的心脏和血管更难保持健康。"
            "您的血糖（A1c）也略高，已经接近糖尿病前期的范围。您的血红蛋白略低，通常说明有轻度贫血。"
            "好消息是：您的血小板和白细胞都正常。这些数字是一个信号，提示您需要做一些改变并和医生好好沟通——不必惊慌。"
        ),
        "glossary": {
            "LDL cholesterol": "“坏”胆固醇。过高时，脂肪会堆积在血管里，增加心脏病和中风的风险。",
            "HDL cholesterol": "“好”胆固醇。帮助清除血液中多余的胆固醇，越高越好。",
            "Triglycerides": "血液中的一种脂肪。过高常与糖、酒精或精制碳水化合物摄入过多有关。",
            "Hemoglobin A1c": "过去三个月血糖的平均值。偏高说明糖尿病前期或糖尿病。",
            "Hemoglobin": "红细胞中运送氧气的蛋白。偏低会让人感到疲劳。",
        },
        "key_explanations": {
            "LDL cholesterol": "这是您的“坏”胆固醇。高于健康目标值。",
            "HDL cholesterol": "这是您的“好”胆固醇。略低于健康目标值。",
            "Triglycerides": "这是血液中的脂肪，您的数值偏高。",
            "Total cholesterol": "总胆固醇，您的数值高于健康范围。",
            "Hemoglobin": "运送氧气的蛋白，您的略低。",
            "Fasting glucose": "空腹血糖，您的略高。",
            "Hemoglobin A1c": "三个月平均血糖，接近糖尿病前期。",
            "Platelets": "帮助凝血的细胞，数值正常。",
        },
        "questions": [
            "我的LDL是160——应该开始服用他汀，还是先尝试饮食和运动？",
            "我的HDL是38——有什么具体方法可以帮助提高？",
            "我的A1c是5.9——我是糖尿病前期吗？需要在家监测血糖吗？",
            "我的血红蛋白是11.8——是否需要检查缺铁性贫血？",
            "我需要看营养师吗？可以帮我转诊吗？",
            "接下来应该做哪些复查？多久之后复查？",
            "这些数值有紧急的吗？还是可以在改善生活方式3个月后再复查？",
        ],
        "caregiver_summary": (
            "检查显示胆固醇和血脂偏高，血糖也稍高。目前没有紧急情况，"
            "但这些数值会增加将来心脏病和糖尿病的风险。需要调整饮食、多运动，必要时服药。"
        ),
        "caregiver_priorities": [
            "两周内预约一次家庭医生复诊。",
            "帮助他/她少吃油炸食品、糖和红肉。",
            "鼓励每天散步20分钟。",
        ],
        "caregiver_warnings": [
            "胸痛、胸闷或疼痛放射到手臂或下巴 —— 立即拨打急救电话。",
            "突然一侧无力、口齿不清或神志不清 —— 立即拨打急救电话。",
            "明显乏力、面色苍白、活动后气短 —— 联系医生。",
        ],
    },
    "hi": {
        "title": "आपकी लैब रिपोर्ट — कोलेस्ट्रॉल और खून की जांच",
        "summary": (
            "आपकी हाल की खून जांच में कुछ संख्याएँ ध्यान देने योग्य हैं। आपका 'खराब' कोलेस्ट्रॉल (LDL) "
            "ज़रूरत से ज़्यादा है, और ट्राइग्लिसराइड्स भी बढ़े हुए हैं। 'अच्छा' कोलेस्ट्रॉल (HDL) थोड़ा कम है। "
            "ये तीनों मिलकर समय के साथ दिल और रक्त वाहिकाओं की सेहत के लिए मुश्किल बना सकते हैं। आपका ब्लड शुगर "
            "(A1c) भी थोड़ा ज़्यादा है, प्री-डायबिटीज़ के पास है। हीमोग्लोबिन थोड़ा कम है — यह हल्की एनीमिया हो सकती है। "
            "अच्छी खबर: आपकी प्लेटलेट्स और सफेद रक्त कोशिकाएँ ठीक हैं। ये संख्याएँ बदलाव लाने और डॉक्टर से बात करने का "
            "संकेत हैं — घबराने की बात नहीं।"
        ),
        "glossary": {
            "LDL cholesterol": "'खराब' कोलेस्ट्रॉल। ज़्यादा होने पर रक्त वाहिकाओं में चर्बी जमा होती है और हार्ट अटैक या स्ट्रोक का खतरा बढ़ता है।",
            "HDL cholesterol": "'अच्छा' कोलेस्ट्रॉल। खून से अतिरिक्त कोलेस्ट्रॉल हटाने में मदद करता है। ज़्यादा बेहतर।",
            "Triglycerides": "खून में एक तरह की चर्बी। चीनी, शराब या सादे कार्ब से बढ़ सकती है।",
            "Hemoglobin A1c": "तीन महीनों का ब्लड शुगर औसत। ज़्यादा होने पर डायबिटीज़ या प्री-डायबिटीज़।",
            "Hemoglobin": "लाल रक्त कोशिकाओं में ऑक्सीजन ले जाने वाला प्रोटीन। कम होने पर थकान हो सकती है।",
        },
        "key_explanations": {
            "LDL cholesterol": "यह आपका 'खराब' कोलेस्ट्रॉल है। स्वस्थ सीमा से ऊपर है।",
            "HDL cholesterol": "यह 'अच्छा' कोलेस्ट्रॉल है। थोड़ा कम है।",
            "Triglycerides": "खून में चर्बी है। सामान्य से ज़्यादा है।",
            "Total cholesterol": "कुल कोलेस्ट्रॉल सामान्य से ज़्यादा है।",
            "Hemoglobin": "ऑक्सीजन ले जाने वाला प्रोटीन थोड़ा कम है।",
            "Fasting glucose": "खाली पेट शुगर थोड़ा ज़्यादा है।",
            "Hemoglobin A1c": "तीन महीनों का औसत शुगर प्री-डायबिटीज़ के पास है।",
            "Platelets": "खून जमाने वाली कोशिकाएँ सामान्य हैं।",
        },
        "questions": [
            "मेरा LDL 160 है — क्या मुझे स्टैटिन शुरू करनी चाहिए, या पहले आहार और व्यायाम?",
            "मेरा HDL 38 है — इसे बढ़ाने के लिए क्या विशेष बदलाव करूँ?",
            "मेरा A1c 5.9 है — क्या मैं प्री-डायबिटिक हूँ? घर पर शुगर नापूँ?",
            "मेरा हीमोग्लोबिन 11.8 है — क्या आयरन की कमी की जांच करनी चाहिए?",
            "क्या मुझे आहार विशेषज्ञ से मिलना चाहिए? कृपया रेफरल दें।",
            "आगे कौन से टेस्ट करूँ और कब?",
            "क्या कोई मान तुरंत ध्यान देने योग्य है, या 3 महीने बाद फिर जांचें?",
        ],
        "caregiver_summary": (
            "इनकी रिपोर्ट में कोलेस्ट्रॉल और चर्बी बढ़ी हुई है, और शुगर भी थोड़ी ज़्यादा है। "
            "कोई आपातकाल नहीं है, पर लंबे समय में दिल और डायबिटीज़ का खतरा बढ़ सकता है। "
            "खाने-पीने में बदलाव, थोड़ा व्यायाम और शायद दवा ज़रूरी हो सकती है।"
        ),
        "caregiver_priorities": [
            "अगले 2 हफ्तों में फैमिली डॉक्टर से अपॉइंटमेंट लें।",
            "तली-भुनी चीज़ें, चीनी और लाल मांस कम बनाएँ।",
            "लगभग हर दिन 20 मिनट टहलने को प्रोत्साहित करें।",
        ],
        "caregiver_warnings": [
            "सीने में दर्द, दबाव, या हाथ/जबड़े तक जाता दर्द — तुरंत 112/911 पर फ़ोन करें।",
            "अचानक एक तरफ कमज़ोरी, बोलने में दिक्कत या भ्रम — तुरंत एम्बुलेंस बुलाएँ।",
            "ज़्यादा थकान, पीलापन, साधारण काम से साँस फूलना — डॉक्टर को बताएँ।",
        ],
    },
    "ar": {
        "title": "نتائج فحوصاتك — صورة الدهون وتعداد الدم",
        "summary": (
            "تحليل دمك الأخير يُظهر بعض الأرقام التي تحتاج إلى انتباه. الكوليسترول 'الضار' (LDL) أعلى من المستوى "
            "الصحي، والدهون الثلاثية أيضاً مرتفعة. الكوليسترول 'الجيد' (HDL) منخفض قليلاً. هذه الثلاثة معاً "
            "تزيد مع الوقت صعوبة الحفاظ على صحة القلب والأوعية. سكر الدم (A1c) أعلى قليلاً من الطبيعي، قريب من "
            "مرحلة ما قبل السكري. الهيموجلوبين منخفض قليلاً — وهذا قد يدل على فقر دم خفيف. "
            "الخبر الجيد: الصفائح وخلايا الدم البيضاء طبيعية. هذه الأرقام إشارة لإجراء تغييرات ومناقشة الطبيب — لا داعي للذعر."
        ),
        "glossary": {
            "LDL cholesterol": "الكوليسترول 'الضار'. عند ارتفاعه، يتراكم الدهن في الأوعية ويزيد خطر الجلطة.",
            "HDL cholesterol": "الكوليسترول 'الجيد'. يساعد على تنظيف الكوليسترول الزائد من الدم. كلما ارتفع كان أفضل.",
            "Triglycerides": "نوع من الدهون في الدم. يرتفع مع كثرة السكر والكحول والنشويات.",
            "Hemoglobin A1c": "متوسط السكر خلال ثلاثة أشهر. ارتفاعه يدل على السكري أو ما قبل السكري.",
            "Hemoglobin": "البروتين الذي يحمل الأكسجين في كريات الدم الحمراء. انخفاضه يسبب التعب.",
        },
        "key_explanations": {
            "LDL cholesterol": "هذا هو الكوليسترول 'الضار' لديك، أعلى من الهدف الصحي.",
            "HDL cholesterol": "الكوليسترول 'الجيد' لديك، أقل قليلاً من الهدف الصحي.",
            "Triglycerides": "دهون في الدم، مستواك أعلى مما ينبغي.",
            "Total cholesterol": "الكوليسترول الكلي أعلى من المدى الصحي.",
            "Hemoglobin": "البروتين الحامل للأكسجين، منخفض قليلاً.",
            "Fasting glucose": "سكر الصيام مرتفع قليلاً.",
            "Hemoglobin A1c": "متوسط سكر ثلاثة أشهر قريب من ما قبل السكري.",
            "Platelets": "الصفائح ضمن المعدل الطبيعي.",
        },
        "questions": [
            "LDL عندي 160 — هل أبدأ بدواء الستاتين أم أجرب الحمية والرياضة أولاً؟",
            "HDL عندي 38 — ما التغييرات المحددة التي ترفعه؟",
            "A1c عندي 5.9 — هل أنا في مرحلة ما قبل السكري؟ هل أقيس السكر في البيت؟",
            "الهيموجلوبين 11.8 — هل نفحص نقص الحديد؟",
            "هل أحتاج إلى اختصاصي تغذية؟ هل يمكنكم تحويلي؟",
            "ما الفحوصات التالية ومتى؟",
            "هل توجد قيم عاجلة، أم أعيد التحليل بعد 3 أشهر من تغيير نمط الحياة؟",
        ],
        "caregiver_summary": (
            "النتائج تُظهر ارتفاع الكوليسترول والدهون في الدم، مع ارتفاع طفيف في السكر. لا توجد حالة طارئة، "
            "لكن هذه الأرقام تزيد خطر القلب والسكري على المدى البعيد. يحتاج إلى تغيير الأكل، زيادة الحركة، وربما دواء."
        ),
        "caregiver_priorities": [
            "حدد موعد متابعة مع طبيب العائلة خلال أسبوعين.",
            "ساعده على طبخ أكل أقل قلياً وسكراً ولحوماً حمراء.",
            "شجعه على المشي 20 دقيقة معظم الأيام.",
        ],
        "caregiver_warnings": [
            "ألم أو ضغط في الصدر أو ألم ينتقل إلى الذراع أو الفك — اتصل بالطوارئ.",
            "ضعف مفاجئ في جانب واحد أو تلعثم بالكلام أو تشوش — اتصل بالطوارئ.",
            "إرهاق شديد، شحوب، أو ضيق تنفس مع نشاط بسيط — اتصل بالطبيب.",
        ],
    },
    "fr": {
        "title": "Vos résultats — bilan lipidique et numération sanguine",
        "summary": (
            "Votre prise de sang montre quelques valeurs à surveiller. Votre « mauvais » cholestérol (LDL) est "
            "plus élevé que la cible, et vos triglycérides sont également hauts. Votre « bon » cholestérol (HDL) "
            "est un peu bas. Ensemble, ces trois facteurs peuvent, avec le temps, fragiliser votre cœur et vos "
            "vaisseaux. Votre glycémie (A1c) est légèrement au-dessus de la normale, proche du pré-diabète. "
            "Votre hémoglobine est un peu basse — souvent signe d'une anémie légère. Bonne nouvelle : vos "
            "plaquettes et vos globules blancs sont normaux. Ces chiffres sont un signal pour changer certaines "
            "habitudes et en parler avec votre médecin — pas une raison de paniquer."
        ),
        "glossary": {
            "LDL cholesterol": "Le « mauvais » cholestérol. Trop haut, la graisse s'accumule dans les artères et augmente le risque d'infarctus.",
            "HDL cholesterol": "Le « bon » cholestérol. Il aide à nettoyer le cholestérol en excès. Plus il est haut, mieux c'est.",
            "Triglycerides": "Un type de graisse dans le sang. Liés au sucre, à l'alcool et aux glucides simples.",
            "Hemoglobin A1c": "Moyenne de la glycémie sur trois mois. Élevée = pré-diabète ou diabète.",
            "Hemoglobin": "Protéine des globules rouges qui transporte l'oxygène. Basse = fatigue.",
        },
        "key_explanations": {
            "LDL cholesterol": "C'est votre « mauvais » cholestérol. Au-dessus de la cible saine.",
            "HDL cholesterol": "C'est votre « bon » cholestérol. Un peu en dessous de la cible.",
            "Triglycerides": "Ce sont des graisses dans le sang. Plus hautes que recommandé.",
            "Total cholesterol": "Cholestérol total au-dessus de la normale.",
            "Hemoglobin": "Protéine transportant l'oxygène. Légèrement basse.",
            "Fasting glucose": "Glycémie à jeun un peu haute.",
            "Hemoglobin A1c": "Moyenne de trois mois, proche du pré-diabète.",
            "Platelets": "Plaquettes normales.",
        },
        "questions": [
            "Mon LDL est à 160 — dois-je commencer une statine ou essayer d'abord alimentation et sport ?",
            "Mon HDL est à 38 — quels changements concrets pour le faire monter ?",
            "Mon A1c est à 5,9 — suis-je pré-diabétique ? Dois-je mesurer ma glycémie à la maison ?",
            "Mon hémoglobine est à 11,8 — doit-on chercher une carence en fer ?",
            "Devrais-je voir un(e) diététicien(ne) ? Pouvez-vous me référer ?",
            "Quels examens de suivi et dans quel délai ?",
            "Certaines valeurs sont-elles urgentes, ou puis-je refaire dans 3 mois après changements ?",
        ],
        "caregiver_summary": (
            "Ses résultats montrent un cholestérol et des graisses sanguines élevés, avec une glycémie un peu haute. "
            "Rien d'urgent, mais ces chiffres augmentent le risque cardiaque et de diabète à long terme. "
            "Il/elle aura besoin de changer son alimentation, de bouger plus et peut-être de prendre un traitement."
        ),
        "caregiver_priorities": [
            "Prenez un rendez-vous de suivi avec le médecin dans les 2 semaines.",
            "Aidez-le/la à cuisiner moins de fritures, moins de sucre, moins de viande rouge.",
            "Encouragez 20 minutes de marche presque tous les jours.",
        ],
        "caregiver_warnings": [
            "Douleur ou pression dans la poitrine, ou douleur irradiant au bras ou à la mâchoire — appelez le 15.",
            "Faiblesse soudaine d'un côté, troubles de la parole ou confusion — appelez le 15.",
            "Fatigue extrême, pâleur, essoufflement pour des efforts banals — appelez le médecin.",
        ],
    },
    "tl": {
        "title": "Mga resulta ng lab — lipid panel at blood count",
        "summary": (
            "Ipinapakita ng blood test mo ang ilang mga numerong dapat bantayan. Mataas ang iyong 'masama' na "
            "kolesterol (LDL), at mataas din ang iyong triglycerides. Medyo mababa ang iyong 'mabuting' "
            "kolesterol (HDL). Kapag pinagsama ang tatlo, sa paglipas ng panahon ay mas mahirap manatiling "
            "malusog ang puso at ugat. Medyo mataas din ang iyong blood sugar (A1c), malapit na sa pre-diabetes. "
            "Medyo mababa ang iyong hemoglobin — karaniwang tanda ng banayad na anemia. Magandang balita: "
            "normal ang iyong platelets at white blood cells. Mga senyales ito para gumawa ng pagbabago at makausap "
            "ang doktor — hindi dahilan para mag-panic."
        ),
        "glossary": {
            "LDL cholesterol": "Ang 'masamang' kolesterol. Kapag masyadong mataas, nag-iipon ang taba sa ugat at nakakataas ng panganib sa puso at stroke.",
            "HDL cholesterol": "Ang 'mabuting' kolesterol. Tumutulong maglinis ng labis na kolesterol. Mas mataas, mas mabuti.",
            "Triglycerides": "Uri ng taba sa dugo. Tumataas dahil sa sobrang asukal, alak, o simple carbs.",
            "Hemoglobin A1c": "Average ng asukal sa dugo sa loob ng 3 buwan. Mataas = diabetes o pre-diabetes.",
            "Hemoglobin": "Protina sa red blood cells na nagdadala ng oxygen. Mababa = pagod.",
        },
        "key_explanations": {
            "LDL cholesterol": "Ito ang iyong 'masamang' kolesterol. Mas mataas kaysa sa healthy target.",
            "HDL cholesterol": "Ito ang iyong 'mabuting' kolesterol. Bahagyang mababa.",
            "Triglycerides": "Taba sa dugo, mas mataas sa dapat.",
            "Total cholesterol": "Kabuuang kolesterol, lampas sa healthy range.",
            "Hemoglobin": "Protina ng oxygen, bahagyang mababa.",
            "Fasting glucose": "Fasting sugar, medyo mataas.",
            "Hemoglobin A1c": "3-buwang average sugar, malapit sa pre-diabetes.",
            "Platelets": "Platelets nasa normal range.",
        },
        "questions": [
            "Ang LDL ko ay 160 — kailangan ko ba ng statin, o subukan muna ang diet at exercise?",
            "Ang HDL ko ay 38 — anong spesipikong pagbabago ang makakatulong?",
            "Ang A1c ko ay 5.9 — pre-diabetic na ba ako? Dapat ba akong magsukat ng sugar sa bahay?",
            "Ang hemoglobin ko ay 11.8 — tingnan ba natin kung may iron deficiency?",
            "Dapat ba akong magpa-konsulta sa dietitian? Makakakuha ba ako ng referral?",
            "Anong mga follow-up tests ang dapat, at kailan?",
            "Mayroon bang urgent, o pwedeng ulitin sa 3 buwan pagkatapos ng lifestyle changes?",
        ],
        "caregiver_summary": (
            "Ipinapakita ng resulta niya ang mataas na kolesterol at taba sa dugo, at bahagyang mataas na sugar. "
            "Walang emergency, pero tumataas ang pangmatagalang panganib ng sakit sa puso at diabetes. "
            "Kailangan niyang baguhin ang pagkain, kumilos pa, at posibleng uminom ng gamot."
        ),
        "caregiver_priorities": [
            "Magpa-schedule ng follow-up sa primary doctor sa susunod na 2 linggo.",
            "Tulungan siyang magluto ng mas kaunting prito, asukal, at pulang karne.",
            "Hikayatin siyang maglakad ng 20 minuto halos araw-araw.",
        ],
        "caregiver_warnings": [
            "Sakit o pressure sa dibdib, o sakit na umaabot sa braso o panga — tawagan ang 911.",
            "Biglaang panghihina sa isang gilid, garalgal na pananalita, o guluhan — tawagan ang 911.",
            "Sobrang pagod, maputla, o hingal sa normal na galaw — tawagan ang doktor.",
        ],
    },
    "vi": {
        "title": "Kết quả xét nghiệm — mỡ máu và công thức máu",
        "summary": (
            "Kết quả xét nghiệm máu của bạn có vài chỉ số cần chú ý. Cholesterol 'xấu' (LDL) cao hơn mức "
            "khuyến nghị, và triglyceride cũng cao. Cholesterol 'tốt' (HDL) hơi thấp. Ba chỉ số này cùng lúc "
            "có thể làm tim và mạch máu khó khỏe theo thời gian. Đường huyết (A1c) hơi cao, gần ngưỡng tiền "
            "tiểu đường. Hemoglobin hơi thấp — thường là thiếu máu nhẹ. Tin tốt: tiểu cầu và bạch cầu bình "
            "thường. Những con số này là tín hiệu để thay đổi lối sống và trao đổi với bác sĩ — không cần hoảng sợ."
        ),
        "glossary": {
            "LDL cholesterol": "Cholesterol 'xấu'. Cao quá làm mỡ tích trong mạch máu, tăng nguy cơ nhồi máu cơ tim.",
            "HDL cholesterol": "Cholesterol 'tốt'. Giúp dọn cholesterol thừa. Càng cao càng tốt.",
            "Triglycerides": "Một loại mỡ trong máu. Tăng khi ăn nhiều đường, rượu, tinh bột tinh luyện.",
            "Hemoglobin A1c": "Trung bình đường huyết 3 tháng. Cao = tiểu đường hoặc tiền tiểu đường.",
            "Hemoglobin": "Protein vận chuyển oxy trong hồng cầu. Thấp gây mệt mỏi.",
        },
        "key_explanations": {
            "LDL cholesterol": "Cholesterol 'xấu' cao hơn mục tiêu lành mạnh.",
            "HDL cholesterol": "Cholesterol 'tốt' hơi thấp.",
            "Triglycerides": "Mỡ trong máu cao hơn bình thường.",
            "Total cholesterol": "Cholesterol tổng cao hơn mức an toàn.",
            "Hemoglobin": "Hemoglobin hơi thấp.",
            "Fasting glucose": "Đường huyết lúc đói hơi cao.",
            "Hemoglobin A1c": "Đường huyết trung bình gần ngưỡng tiền tiểu đường.",
            "Platelets": "Tiểu cầu bình thường.",
        },
        "questions": [
            "LDL của tôi là 160 — tôi nên dùng statin hay thử ăn uống và tập trước?",
            "HDL của tôi là 38 — thay đổi cụ thể gì để tăng lên?",
            "A1c của tôi là 5,9 — tôi có tiền tiểu đường không? Có cần đo đường tại nhà?",
            "Hemoglobin của tôi là 11,8 — có cần kiểm tra thiếu sắt?",
            "Tôi có nên gặp chuyên gia dinh dưỡng? Có thể giới thiệu không?",
            "Cần xét nghiệm theo dõi nào và khi nào?",
            "Có chỉ số nào cần xử lý gấp, hay tôi có thể xét nghiệm lại sau 3 tháng thay đổi lối sống?",
        ],
        "caregiver_summary": (
            "Kết quả cho thấy cholesterol và mỡ máu cao, đường huyết hơi cao. Không khẩn cấp, nhưng những "
            "con số này làm tăng nguy cơ bệnh tim và tiểu đường lâu dài. Có thể cần thay đổi ăn uống, vận "
            "động nhiều hơn, và có thể dùng thuốc."
        ),
        "caregiver_priorities": [
            "Đặt lịch tái khám với bác sĩ gia đình trong 2 tuần tới.",
            "Giúp nấu ít đồ chiên, ít đường, ít thịt đỏ.",
            "Khuyến khích đi bộ 20 phút hầu hết các ngày.",
        ],
        "caregiver_warnings": [
            "Đau, tức ngực, hoặc đau lan xuống cánh tay hoặc hàm — gọi cấp cứu.",
            "Đột ngột yếu một bên, nói ngọng, hoặc lú lẫn — gọi cấp cứu.",
            "Rất mệt, da xanh, hoặc khó thở khi vận động nhẹ — gọi bác sĩ.",
        ],
    },
}


DISCHARGE_TEXT: Dict[str, Dict[str, Any]] = {
    "en": {
        "title": "Hospital discharge — pneumonia recovery plan",
        "summary": (
            "You were in the hospital because of a lung infection called pneumonia in the lower right part of "
            "your lung. The team treated you with strong antibiotics through an IV, and your breathing got better. "
            "You are well enough to go home, but the infection is not 100% gone yet — you still need to finish "
            "antibiotic pills at home for 5 more days. Use the inhaler only when you feel short of breath, up to "
            "every 4 hours. Keep taking your blood pressure pill (lisinopril) as before. Drink plenty of water, "
            "rest, and slowly return to normal activity. See your regular doctor in about a week, and get a "
            "follow-up chest X-ray in 4 weeks to make sure your lungs are fully clear."
        ),
        "glossary": {
            "Pneumonia": "An infection in the lungs. It causes cough, fever, and trouble breathing.",
            "Oxygen saturation": "How much oxygen is in your blood. 95% or higher is normal.",
            "Amoxicillin-clavulanate": "An antibiotic pill (brand name Augmentin) that kills the bacteria causing your infection.",
            "Lisinopril": "A pill that lowers blood pressure and protects your kidneys.",
            "Albuterol": "An inhaler that opens your airways when you feel short of breath.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "Your oxygen level is back in the healthy range.",
            "Pneumonia (right lower lobe)": "You had a lung infection; it is getting better but not fully gone.",
            "Blood pressure (chronic)": "Your blood pressure is under control with your current pill.",
            "Antibiotic course remaining": "Finish all 5 days, even if you feel better sooner.",
            "Inhaler (albuterol)": "Use only when short of breath — not on a schedule.",
        },
        "questions": [
            "When exactly should I stop the inhaler, and how do I know if I'm using it too much?",
            "Is it safe to go back to work or school, and when?",
            "What are signs that the pneumonia is coming back and not just a slow recovery?",
            "Do I need the pneumonia or flu vaccine after this?",
            "Should I change anything about my lisinopril while I recover?",
            "What should I do if I miss a dose of the antibiotic?",
            "Can you schedule my follow-up X-ray and primary care visit before I leave?",
        ],
        "caregiver_summary": (
            "They were in the hospital for a lung infection (pneumonia) and are going home to finish recovering. "
            "They still need to take antibiotic pills for 5 more days, use an inhaler only when short of breath, "
            "and continue their blood pressure pill. They should rest, drink fluids, and avoid heavy activity for a week."
        ),
        "caregiver_priorities": [
            "Make sure they take the antibiotic twice a day for the full 5 days.",
            "Help them see their regular doctor in 7 days and do a chest X-ray in 4 weeks.",
            "Keep them hydrated and make sure they sleep and rest.",
        ],
        "caregiver_warnings": [
            "Fever over 101°F (38.3°C), worse cough, or trouble breathing — call the doctor or go to the ER.",
            "Chest pain or confusion — call 911.",
            "Bluish lips, cannot finish a sentence from being out of breath — call 911.",
        ],
    },
    "es": {
        "title": "Alta del hospital — plan de recuperación por neumonía",
        "summary": (
            "Estuvo en el hospital por una infección pulmonar llamada neumonía en la parte inferior derecha del "
            "pulmón. Le trataron con antibióticos fuertes por vía intravenosa y su respiración mejoró. Ya está "
            "bien para irse a casa, pero la infección aún no está totalmente curada — debe terminar las pastillas "
            "de antibiótico en casa durante 5 días más. Use el inhalador solo cuando sienta falta de aire, hasta "
            "cada 4 horas. Siga tomando su pastilla para la presión (lisinopril) como antes. Beba mucha agua, "
            "descanse y vuelva poco a poco a sus actividades. Vea a su médico de cabecera en una semana y "
            "hágase una radiografía de tórax en 4 semanas."
        ),
        "glossary": {
            "Pneumonia": "Una infección en los pulmones. Causa tos, fiebre y dificultad para respirar.",
            "Oxygen saturation": "Cuánto oxígeno hay en su sangre. 95% o más es normal.",
            "Amoxicillin-clavulanate": "Un antibiótico (Augmentin) que mata las bacterias de la infección.",
            "Lisinopril": "Una pastilla que baja la presión y protege los riñones.",
            "Albuterol": "Un inhalador que abre las vías respiratorias cuando falta el aire.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "Su oxígeno está de nuevo en rango normal.",
            "Pneumonia (right lower lobe)": "Tuvo una infección pulmonar; está mejorando pero no curada del todo.",
            "Blood pressure (chronic)": "Su presión está controlada con la pastilla actual.",
            "Antibiotic course remaining": "Termine los 5 días, aunque se sienta mejor antes.",
            "Inhaler (albuterol)": "Úselo solo si le falta el aire — no por horario.",
        },
        "questions": [
            "¿Cuándo exactamente debo dejar el inhalador y cómo sé si lo uso demasiado?",
            "¿Cuándo es seguro volver al trabajo o al colegio?",
            "¿Qué signos indican que la neumonía está volviendo y no solo una recuperación lenta?",
            "¿Debo vacunarme contra la neumonía o la gripe después de esto?",
            "¿Debo cambiar algo del lisinopril mientras me recupero?",
            "¿Qué hago si me olvido una dosis del antibiótico?",
            "¿Pueden agendarme la radiografía y la visita al médico antes de irme?",
        ],
        "caregiver_summary": (
            "Estuvo hospitalizado/a por una infección pulmonar (neumonía) y vuelve a casa para terminar de "
            "recuperarse. Debe tomar antibióticos por 5 días más, usar inhalador solo si falta el aire y seguir "
            "con la pastilla de la presión. Debe descansar, beber líquidos y evitar esfuerzos por una semana."
        ),
        "caregiver_priorities": [
            "Asegúrese de que tome el antibiótico dos veces al día los 5 días completos.",
            "Ayúdele a ver al médico en 7 días y a hacer la radiografía en 4 semanas.",
            "Manténgale hidratado/a y que descanse bien.",
        ],
        "caregiver_warnings": [
            "Fiebre sobre 38.3°C, tos peor o dificultad para respirar — llame al médico o vaya a urgencias.",
            "Dolor de pecho o confusión — llame al 911.",
            "Labios azulados, no puede terminar una frase por falta de aire — llame al 911.",
        ],
    },
    "zh": {
        "title": "出院摘要 —— 肺炎康复计划",
        "summary": (
            "您因为右下肺的肺炎住院治疗。医院通过静脉注射给您使用了强效抗生素，您的呼吸明显好转。"
            "现在可以回家，但感染还没有完全好——您需要在家继续服用抗生素5天。只在感到气短时使用吸入剂，"
            "每4小时最多一次。像以前一样继续吃降压药（赖诺普利）。多喝水、多休息，逐渐恢复正常活动。"
            "一周后去看您的家庭医生，4周后做一次胸部X光复查，以确保肺部完全恢复。"
        ),
        "glossary": {
            "Pneumonia": "肺部感染。会引起咳嗽、发热和呼吸困难。",
            "Oxygen saturation": "血液中氧气的含量。95%以上为正常。",
            "Amoxicillin-clavulanate": "一种抗生素（商品名 Augmentin），杀死引起感染的细菌。",
            "Lisinopril": "一种降血压药，同时保护肾脏。",
            "Albuterol": "一种吸入剂，在气短时扩张气道。",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "血氧已恢复到健康范围。",
            "Pneumonia (right lower lobe)": "您曾有肺部感染，目前在好转但尚未完全康复。",
            "Blood pressure (chronic)": "血压目前控制良好。",
            "Antibiotic course remaining": "即使感觉好转，也要把5天疗程吃完。",
            "Inhaler (albuterol)": "只在气短时用，不要定时使用。",
        },
        "questions": [
            "我什么时候可以停用吸入剂？怎么判断使用是否过多？",
            "什么时候可以回去工作或上学？",
            "什么迹象说明肺炎复发而不仅是恢复慢？",
            "之后需要打肺炎或流感疫苗吗？",
            "康复期间我的赖诺普利需要调整吗？",
            "如果忘记吃一剂抗生素怎么办？",
            "能不能在出院前帮我预约好X光和复诊？",
        ],
        "caregiver_summary": (
            "他/她因肺炎住院，现在回家继续康复。还需要吃5天抗生素，只在气短时使用吸入剂，"
            "并继续吃降压药。需要多休息、多喝水，一周内避免剧烈活动。"
        ),
        "caregiver_priorities": [
            "确保5天内按时每天两次服用抗生素。",
            "协助他/她一周后复诊，4周后做胸部X光。",
            "保持水分充足，好好休息。",
        ],
        "caregiver_warnings": [
            "发烧超过38.3°C，咳嗽加重或呼吸困难——联系医生或去急诊。",
            "胸痛或神志不清——立即拨打急救电话。",
            "嘴唇发青，气短到说不出完整的话——立即拨打急救电话。",
        ],
    },
    "hi": {
        "title": "अस्पताल से छुट्टी — निमोनिया से उबरने की योजना",
        "summary": (
            "आप दाएँ फेफड़े के निचले हिस्से में निमोनिया के कारण अस्पताल में थे। टीम ने आपको नस के ज़रिए मज़बूत "
            "एंटीबायोटिक्स दिए और आपकी साँस बेहतर हो गई। अब आप घर जा सकते हैं, पर संक्रमण पूरी तरह गया नहीं है — "
            "घर पर 5 दिन और एंटीबायोटिक गोलियाँ लेनी हैं। साँस फूलने पर ही इनहेलर इस्तेमाल करें, 4 घंटे में एक बार तक। "
            "अपनी ब्लड प्रेशर की गोली (lisinopril) पहले की तरह लेते रहें। खूब पानी पिएँ, आराम करें और धीरे-धीरे "
            "सामान्य काम पर लौटें। एक हफ्ते में डॉक्टर से मिलें और 4 हफ्ते में चेस्ट एक्सरे करवाएँ।"
        ),
        "glossary": {
            "Pneumonia": "फेफड़ों का संक्रमण। खाँसी, बुखार और साँस की तकलीफ कराता है।",
            "Oxygen saturation": "खून में ऑक्सीजन की मात्रा। 95% या ऊपर सामान्य है।",
            "Amoxicillin-clavulanate": "एंटीबायोटिक गोली (Augmentin), संक्रमण के बैक्टीरिया मारती है।",
            "Lisinopril": "ब्लड प्रेशर कम करने और किडनी की रक्षा करने वाली गोली।",
            "Albuterol": "साँस फूलने पर वायुमार्ग खोलने वाला इनहेलर।",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "ऑक्सीजन स्तर सामान्य सीमा में आ गया है।",
            "Pneumonia (right lower lobe)": "फेफड़ों का संक्रमण था, अब बेहतर हो रहा है पर पूरी तरह ठीक नहीं हुआ।",
            "Blood pressure (chronic)": "ब्लड प्रेशर गोली से नियंत्रित है।",
            "Antibiotic course remaining": "5 दिन पूरी करें, भले ही पहले अच्छा लगे।",
            "Inhaler (albuterol)": "केवल साँस फूलने पर, नियमित नहीं।",
        },
        "questions": [
            "इनहेलर कब बंद करना है? ज़्यादा इस्तेमाल का कैसे पता चले?",
            "काम या स्कूल कब लौट सकते हैं?",
            "निमोनिया वापस आने के कौन से संकेत हैं, धीमी रिकवरी से अलग?",
            "क्या मुझे निमोनिया या फ्लू का टीका लगवाना चाहिए?",
            "रिकवरी के दौरान lisinopril में कोई बदलाव?",
            "अगर एंटीबायोटिक की खुराक छूट जाए तो क्या करें?",
            "क्या छुट्टी से पहले एक्सरे और डॉक्टर अपॉइंटमेंट बुक कर सकते हैं?",
        ],
        "caregiver_summary": (
            "उन्हें निमोनिया की वजह से अस्पताल में भर्ती किया गया था और अब घर पर ठीक हो रहे हैं। "
            "5 दिन और एंटीबायोटिक गोलियाँ लेनी हैं, साँस फूलने पर इनहेलर, और ब्लड प्रेशर गोली जारी रखें। "
            "एक हफ्ते आराम, पानी ज़्यादा, और भारी काम से परहेज़।"
        ),
        "caregiver_priorities": [
            "पूरे 5 दिन, दिन में दो बार एंटीबायोटिक ज़रूर लें।",
            "7 दिन में डॉक्टर से मिलवाएँ और 4 हफ्ते में एक्सरे।",
            "पानी ज़्यादा पिलाएँ और अच्छी नींद सुनिश्चित करें।",
        ],
        "caregiver_warnings": [
            "बुखार 38.3°C से ऊपर, खाँसी बिगड़ना, साँस की तकलीफ — डॉक्टर या आपातकाल।",
            "सीने में दर्द या भ्रम — तुरंत एम्बुलेंस।",
            "होंठ नीले पड़ना, साँस फूलने से वाक्य पूरा न कर पाना — तुरंत एम्बुलेंस।",
        ],
    },
    "ar": {
        "title": "خروج من المستشفى — خطة التعافي من الالتهاب الرئوي",
        "summary": (
            "دخلتَ المستشفى بسبب التهاب رئوي في الجزء السفلي الأيمن من الرئة. عالجك الفريق بمضادات حيوية قوية "
            "عبر الوريد، وتحسّن تنفّسك. أنت الآن بصحة كافية للعودة إلى المنزل، لكن العدوى لم تنتهِ تماماً — يجب "
            "إكمال حبوب المضاد الحيوي في البيت لمدة 5 أيام أخرى. استخدم البخاخ فقط عند ضيق التنفس، كل 4 ساعات "
            "كحد أقصى. استمر على حبة الضغط (ليزينوبريل) كالمعتاد. اشرب الماء، استرح، وارجع إلى نشاطك ببطء. "
            "راجع طبيب العائلة بعد أسبوع، وأجرِ صورة صدر بعد 4 أسابيع."
        ),
        "glossary": {
            "Pneumonia": "عدوى في الرئة. تسبب السعال والحمى وضيق التنفس.",
            "Oxygen saturation": "نسبة الأكسجين في الدم. 95٪ أو أعلى طبيعي.",
            "Amoxicillin-clavulanate": "مضاد حيوي (اسمه التجاري Augmentin) يقتل البكتيريا.",
            "Lisinopril": "حبة لخفض الضغط وحماية الكلى.",
            "Albuterol": "بخاخ يوسّع المجاري التنفسية عند ضيق النفس.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "مستوى الأكسجين عاد إلى النطاق الصحي.",
            "Pneumonia (right lower lobe)": "كانت لديك عدوى رئوية، تتحسن لكن لم تنتهِ.",
            "Blood pressure (chronic)": "ضغط الدم مسيطر عليه بحبتك الحالية.",
            "Antibiotic course remaining": "أكمل الخمسة أيام حتى لو تحسنت.",
            "Inhaler (albuterol)": "استخدمه عند ضيق النفس فقط — لا بجدول زمني.",
        },
        "questions": [
            "متى أوقف البخاخ؟ كيف أعرف إن كنت أستخدمه كثيراً؟",
            "متى يمكنني العودة للعمل أو المدرسة بأمان؟",
            "ما علامات عودة الالتهاب الرئوي بدلاً من التعافي البطيء؟",
            "هل أحتاج إلى لقاح الالتهاب الرئوي أو الإنفلونزا لاحقاً؟",
            "هل أغيّر شيئاً بخصوص ليزينوبريل أثناء التعافي؟",
            "ماذا أفعل إذا نسيت جرعة مضاد حيوي؟",
            "هل يمكن حجز موعد الأشعة والمتابعة قبل خروجي؟",
        ],
        "caregiver_summary": (
            "دخل/ت المستشفى بسبب التهاب رئوي، والآن يعود/تعود للبيت لإكمال التعافي. "
            "يحتاج/تحتاج إلى مضاد حيوي 5 أيام، بخاخ عند ضيق النفس، ومتابعة حبة الضغط. "
            "يجب الراحة وشرب السوائل وتجنب المجهود لأسبوع."
        ),
        "caregiver_priorities": [
            "تأكد من تناول المضاد الحيوي مرتين يومياً خلال الخمسة أيام كاملة.",
            "ساعد في متابعة الطبيب بعد 7 أيام وصورة الصدر بعد 4 أسابيع.",
            "الترطيب الجيد والنوم الكافي.",
        ],
        "caregiver_warnings": [
            "حرارة فوق 38.3°م، سعال أسوأ، أو ضيق تنفس — اتصل بالطبيب أو اذهب إلى الطوارئ.",
            "ألم في الصدر أو تشوش — اتصل بالطوارئ فوراً.",
            "شفاه زرقاء أو ضيق نفس شديد — اتصل بالطوارئ فوراً.",
        ],
    },
    "fr": {
        "title": "Sortie d'hôpital — plan de récupération après pneumonie",
        "summary": (
            "Vous étiez à l'hôpital pour une infection du poumon appelée pneumonie, dans la partie inférieure "
            "droite du poumon. L'équipe vous a traité(e) avec des antibiotiques forts par perfusion, et votre "
            "respiration s'est améliorée. Vous pouvez rentrer, mais l'infection n'est pas complètement guérie : "
            "vous devez continuer les antibiotiques en comprimés à la maison pendant 5 jours. Utilisez l'inhalateur "
            "uniquement en cas d'essoufflement, au maximum toutes les 4 heures. Continuez votre comprimé pour la "
            "tension (lisinopril) comme avant. Buvez beaucoup, reposez-vous, reprenez doucement vos activités. "
            "Consultez votre médecin traitant dans une semaine et faites une radio de contrôle dans 4 semaines."
        ),
        "glossary": {
            "Pneumonia": "Une infection des poumons. Provoque toux, fièvre et difficulté à respirer.",
            "Oxygen saturation": "Taux d'oxygène dans le sang. 95 % ou plus est normal.",
            "Amoxicillin-clavulanate": "Un antibiotique (Augmentin) qui tue les bactéries responsables.",
            "Lisinopril": "Un comprimé qui baisse la tension et protège les reins.",
            "Albuterol": "Un inhalateur qui ouvre les voies respiratoires en cas d'essoufflement.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "Votre oxygène est de nouveau dans la norme.",
            "Pneumonia (right lower lobe)": "Vous aviez une infection pulmonaire ; elle s'améliore.",
            "Blood pressure (chronic)": "Votre tension est bien contrôlée.",
            "Antibiotic course remaining": "Terminez les 5 jours même si vous allez mieux.",
            "Inhaler (albuterol)": "À utiliser seulement en cas d'essoufflement.",
        },
        "questions": [
            "Quand dois-je arrêter l'inhalateur, et comment savoir si j'en abuse ?",
            "Quand puis-je reprendre le travail ou l'école ?",
            "Quels signes montrent que la pneumonie revient plutôt qu'une récupération lente ?",
            "Ai-je besoin d'un vaccin contre la pneumonie ou la grippe après ça ?",
            "Dois-je modifier le lisinopril pendant ma récupération ?",
            "Que faire si j'oublie une dose d'antibiotique ?",
            "Pouvez-vous planifier ma radio et ma consultation avant que je parte ?",
        ],
        "caregiver_summary": (
            "Il/elle était hospitalisé(e) pour une infection pulmonaire (pneumonie) et rentre finir la récupération. "
            "Il faut prendre un antibiotique encore 5 jours, utiliser un inhalateur seulement en cas d'essoufflement, "
            "et continuer le comprimé de tension. Repos, hydratation, pas d'effort pendant une semaine."
        ),
        "caregiver_priorities": [
            "Veiller à ce qu'il/elle prenne l'antibiotique deux fois par jour pendant 5 jours.",
            "Consultation chez le médecin dans 7 jours, radio dans 4 semaines.",
            "Bien hydrater et favoriser le repos.",
        ],
        "caregiver_warnings": [
            "Fièvre > 38,3°C, toux plus forte, difficulté à respirer — appeler le médecin ou aller aux urgences.",
            "Douleur thoracique ou confusion — appeler le 15.",
            "Lèvres bleues, impossibilité de finir une phrase — appeler le 15.",
        ],
    },
    "tl": {
        "title": "Pag-discharge sa ospital — plano ng paggaling mula sa pneumonia",
        "summary": (
            "Naospital ka dahil sa pneumonia sa kanang ibabang bahagi ng baga. Inalagaan ka sa pamamagitan ng "
            "malakas na antibiotic sa IV at gumanda ang paghinga mo. Maaari ka nang umuwi, pero hindi pa 100% "
            "na gumaling ang impeksyon — kailangan mong tapusin ang antibiotic na tableta sa bahay ng 5 araw pa. "
            "Gamitin ang inhaler lamang kung nahihirapan sa paghinga, hanggang bawat 4 na oras. Ipagpatuloy ang "
            "lisinopril sa dating dosis. Uminom ng maraming tubig, magpahinga, at unti-unting bumalik sa normal "
            "na aktibidad. Bumalik sa primary doctor sa loob ng isang linggo at magpa-chest X-ray pagkaraan ng 4 na linggo."
        ),
        "glossary": {
            "Pneumonia": "Impeksyon sa baga. Nagdudulot ng ubo, lagnat, at hirap sa paghinga.",
            "Oxygen saturation": "Dami ng oxygen sa dugo mo. 95% pataas ay normal.",
            "Amoxicillin-clavulanate": "Antibiotic (Augmentin) na pumapatay ng bacteria.",
            "Lisinopril": "Gamot na nagpapababa ng presyon at nagpoprotekta sa bato.",
            "Albuterol": "Inhaler na nagbubukas ng airway kapag mahirap huminga.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "Bumalik sa healthy range ang oxygen level.",
            "Pneumonia (right lower lobe)": "Nagkaroon ng impeksyon sa baga, gumagaling na pero hindi pa tapos.",
            "Blood pressure (chronic)": "Kontrolado ang presyon gamit ang kasalukuyang gamot.",
            "Antibiotic course remaining": "Tapusin ang 5 araw kahit gumaling na.",
            "Inhaler (albuterol)": "Gamitin lamang kapag hingal — hindi naka-schedule.",
        },
        "questions": [
            "Kailan ko ihihinto ang inhaler? Paano ko malalaman kung sobra na ang paggamit?",
            "Kailan ligtas bumalik sa trabaho o paaralan?",
            "Anong mga senyales na bumabalik ang pneumonia, hindi lang mabagal na paggaling?",
            "Kailangan ko ba ang bakuna sa pneumonia o trangkaso pagkatapos nito?",
            "Dapat ko bang baguhin ang lisinopril habang gumagaling?",
            "Ano ang gagawin kung nakalimutan ang dosis ng antibiotic?",
            "Pwede bang i-schedule ang X-ray at doctor visit bago ako umalis?",
        ],
        "caregiver_summary": (
            "Naospital siya dahil sa pneumonia at uuwi na para tapusin ang paggaling. "
            "Kailangan niyang uminom ng antibiotic pa ng 5 araw, gumamit ng inhaler kapag hingal, at ituloy ang "
            "gamot sa presyon. Magpahinga, uminom ng tubig, at iwasan ang mabigat na galaw sa isang linggo."
        ),
        "caregiver_priorities": [
            "Siguraduhing dalawang beses sa araw uminom ng antibiotic sa buong 5 araw.",
            "Tulungang bumalik sa doktor sa loob ng 7 araw at X-ray sa 4 na linggo.",
            "Panatilihing hydrated at magpahinga nang mabuti.",
        ],
        "caregiver_warnings": [
            "Lagnat higit 38.3°C, lumalalang ubo, o hirap sa paghinga — tumawag sa doktor o pumunta sa ER.",
            "Sakit ng dibdib o guluhan — tawagan ang 911.",
            "Asul na labi, hindi makatapos ng pangungusap dahil hingal — tawagan ang 911.",
        ],
    },
    "vi": {
        "title": "Xuất viện — kế hoạch hồi phục sau viêm phổi",
        "summary": (
            "Bạn vào viện vì viêm phổi ở thùy dưới phổi phải. Bệnh viện đã điều trị bằng kháng sinh mạnh qua "
            "đường truyền, và hơi thở của bạn đã cải thiện. Bạn đủ khỏe để về nhà, nhưng nhiễm trùng chưa hết "
            "hoàn toàn — cần tiếp tục uống kháng sinh tại nhà trong 5 ngày nữa. Chỉ dùng ống hít khi khó thở, "
            "tối đa mỗi 4 giờ. Tiếp tục uống thuốc huyết áp (lisinopril) như trước. Uống nhiều nước, nghỉ ngơi, "
            "trở lại hoạt động dần dần. Khám lại bác sĩ gia đình sau một tuần, chụp X-quang phổi sau 4 tuần."
        ),
        "glossary": {
            "Pneumonia": "Nhiễm trùng phổi, gây ho, sốt, khó thở.",
            "Oxygen saturation": "Lượng oxy trong máu. 95% trở lên là bình thường.",
            "Amoxicillin-clavulanate": "Kháng sinh (Augmentin) tiêu diệt vi khuẩn gây bệnh.",
            "Lisinopril": "Thuốc hạ huyết áp, bảo vệ thận.",
            "Albuterol": "Ống hít mở đường thở khi khó thở.",
        },
        "key_explanations": {
            "Oxygen saturation (on discharge)": "Độ bão hòa oxy đã trở về bình thường.",
            "Pneumonia (right lower lobe)": "Nhiễm trùng phổi đang đỡ dần, chưa khỏi hẳn.",
            "Blood pressure (chronic)": "Huyết áp đang kiểm soát tốt.",
            "Antibiotic course remaining": "Uống đủ 5 ngày dù đã thấy khỏe.",
            "Inhaler (albuterol)": "Chỉ dùng khi khó thở, không dùng theo giờ.",
        },
        "questions": [
            "Khi nào tôi nên ngưng ống hít? Làm sao biết tôi dùng quá nhiều?",
            "Khi nào có thể quay lại làm việc hoặc đi học?",
            "Dấu hiệu nào cho thấy viêm phổi tái phát, không chỉ là hồi phục chậm?",
            "Tôi có cần tiêm vắc-xin phổi hoặc cúm sau đợt này không?",
            "Có cần điều chỉnh lisinopril trong thời gian hồi phục?",
            "Nếu quên một liều kháng sinh thì làm gì?",
            "Có thể hẹn X-quang và tái khám trước khi xuất viện không?",
        ],
        "caregiver_summary": (
            "Người thân của bạn nhập viện vì viêm phổi và đang về nhà để tiếp tục hồi phục. "
            "Cần uống kháng sinh thêm 5 ngày, dùng ống hít khi khó thở, và tiếp tục thuốc huyết áp. "
            "Nên nghỉ ngơi, uống nhiều nước, tránh vận động mạnh trong một tuần."
        ),
        "caregiver_priorities": [
            "Đảm bảo uống kháng sinh hai lần/ngày đủ 5 ngày.",
            "Đưa đi tái khám sau 7 ngày và chụp X-quang sau 4 tuần.",
            "Bù nước và nghỉ ngơi đầy đủ.",
        ],
        "caregiver_warnings": [
            "Sốt trên 38,3°C, ho nặng hơn, khó thở — gọi bác sĩ hoặc đến cấp cứu.",
            "Đau ngực hoặc lú lẫn — gọi cấp cứu.",
            "Môi tím, không nói hết câu vì khó thở — gọi cấp cứu ngay.",
        ],
    },
}


RX_TEXT: Dict[str, Dict[str, Any]] = {
    "en": {
        "title": "Your prescription — metformin, atorvastatin, aspirin",
        "summary": (
            "Your doctor gave you three medicines to take together. Metformin helps your body use insulin better "
            "and lowers blood sugar — take it with breakfast and dinner so your stomach feels better. Atorvastatin "
            "lowers your cholesterol and protects your heart — take it at night. Avoid grapefruit juice because it "
            "can make the pill too strong. Low-dose aspirin helps prevent a heart attack or stroke — take it once a "
            "day. Tell your doctor right away if you feel muscle pain that is not from exercise, unusual bruising, "
            "or bleeding that doesn't stop. Refills are allowed 3 times, so you won't run out if you keep up."
        ),
        "glossary": {
            "Metformin": "A common diabetes pill that lowers your blood sugar without making it too low.",
            "Atorvastatin": "A statin — a pill that lowers 'bad' cholesterol and protects your heart.",
            "Aspirin": "At a low dose (81 mg), this pill helps keep blood from clotting and prevents heart attacks.",
            "Statin": "A family of pills that lower cholesterol by slowing how your liver makes it.",
            "Grapefruit interaction": "Grapefruit juice blocks how your body breaks down some statins and can raise the drug level in your blood.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "One pill with breakfast and one with dinner — lowers sugar.",
            "Atorvastatin 20 mg":  "One pill at night — lowers cholesterol. Skip grapefruit juice.",
            "Aspirin 81 mg":       "One small pill every day — protects your heart.",
            "Bleeding/muscle pain":"Tell your doctor — these can be side effects to watch for.",
        },
        "questions": [
            "What side effects should I watch for in the first 2 weeks of each medicine?",
            "If I miss a dose, should I take it when I remember or skip it?",
            "Can I take these with my other supplements or over-the-counter medicines?",
            "How soon should we recheck my cholesterol and blood sugar to see if these are working?",
            "Is it ok to drink alcohol with metformin or atorvastatin?",
            "Do I need to watch my kidneys or liver while taking these?",
            "What should I do if I get muscle pain or unusual bleeding?",
        ],
        "caregiver_summary": (
            "They now take three medicines: metformin twice a day with meals for blood sugar, atorvastatin once at "
            "night for cholesterol, and a small daily aspirin for heart protection. They should avoid grapefruit "
            "juice and report muscle pain or unusual bleeding right away."
        ),
        "caregiver_priorities": [
            "Set up a daily pill box or phone reminder so doses aren't missed.",
            "Throw out grapefruit juice and warn others in the house.",
            "Check in weekly and ask about muscle pain, bruising, or stomach upset.",
        ],
        "caregiver_warnings": [
            "Severe muscle pain or dark urine — call the doctor today.",
            "Bleeding that won't stop or black stools — go to the ER.",
            "Severe nausea or confusion — call 911.",
        ],
    },
    "es": {
        "title": "Su receta — metformina, atorvastatina, aspirina",
        "summary": (
            "El médico le recetó tres medicamentos para tomar juntos. La metformina ayuda a su cuerpo a usar "
            "mejor la insulina y baja el azúcar — tómela con desayuno y cena para que no le caiga mal. La "
            "atorvastatina baja el colesterol y protege el corazón — tómela en la noche. Evite el jugo de "
            "toronja (pomelo) porque puede hacer la pastilla demasiado fuerte. La aspirina en dosis baja "
            "ayuda a prevenir infartos — una vez al día. Avise al médico si tiene dolor muscular que no sea "
            "por ejercicio, hematomas raros o sangrado que no para. Hay 3 recargas, así no se quedará sin."
        ),
        "glossary": {
            "Metformin": "Pastilla común para la diabetes que baja el azúcar sin hacerlo demasiado bajo.",
            "Atorvastatin": "Una estatina — pastilla que baja el colesterol 'malo' y protege el corazón.",
            "Aspirin": "En dosis baja (81 mg), previene coágulos y ataques al corazón.",
            "Statin": "Familia de pastillas que bajan el colesterol frenando cómo el hígado lo produce.",
            "Grapefruit interaction": "El jugo de toronja bloquea cómo el cuerpo procesa algunas estatinas y puede subir el nivel del medicamento.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "Una pastilla con desayuno y una con cena — baja el azúcar.",
            "Atorvastatin 20 mg":  "Una pastilla en la noche — baja el colesterol. Evite jugo de toronja.",
            "Aspirin 81 mg":       "Una pastilla pequeña cada día — protege el corazón.",
            "Bleeding/muscle pain":"Avise al médico — pueden ser efectos a vigilar.",
        },
        "questions": [
            "¿Qué efectos secundarios debo observar en las primeras 2 semanas?",
            "Si me olvido una dosis, ¿la tomo al recordar o la salto?",
            "¿Puedo tomar esto con mis suplementos u otros medicamentos?",
            "¿Cuándo revisamos el colesterol y el azúcar para ver si funciona?",
            "¿Puedo tomar alcohol con metformina o atorvastatina?",
            "¿Necesito controlar mis riñones o hígado con estos?",
            "¿Qué hago si tengo dolor muscular o sangrado raro?",
        ],
        "caregiver_summary": (
            "Ahora toma tres medicinas: metformina dos veces al día con comidas para el azúcar, atorvastatina "
            "una vez en la noche para el colesterol, y una aspirina pequeña diaria para el corazón. Debe "
            "evitar jugo de toronja y avisar de dolor muscular o sangrado raro."
        ),
        "caregiver_priorities": [
            "Usar pastillero diario o recordatorio en el teléfono.",
            "Tirar el jugo de toronja y avisar en casa.",
            "Preguntar semanalmente por dolor muscular, moretones o malestar estomacal.",
        ],
        "caregiver_warnings": [
            "Dolor muscular fuerte u orina oscura — llame al médico hoy.",
            "Sangrado que no para o heces negras — vaya a urgencias.",
            "Náuseas fuertes o confusión — llame al 911.",
        ],
    },
    "zh": {
        "title": "您的处方 —— 二甲双胍、阿托伐他汀、阿司匹林",
        "summary": (
            "医生给您开了三种药一起服用。二甲双胍帮助身体更好利用胰岛素并降低血糖——随早餐和晚餐服用，"
            "可以减少胃部不适。阿托伐他汀降低胆固醇、保护心脏——睡前服用。避免喝西柚（葡萄柚）汁，"
            "否则药物浓度会升高。小剂量阿司匹林帮助预防心脏病和中风——每天一次。"
            "如果出现非运动引起的肌肉疼痛、异常瘀青或流血不止，立刻告诉医生。可续药3次，不会断药。"
        ),
        "glossary": {
            "Metformin": "常见的糖尿病药，能降血糖但不会过低。",
            "Atorvastatin": "他汀类药物，降低“坏”胆固醇，保护心脏。",
            "Aspirin": "小剂量（81毫克）可防止血凝块，预防心脏病。",
            "Statin": "一类通过减少肝脏生成胆固醇来降脂的药物。",
            "Grapefruit interaction": "西柚汁会影响他汀类药物代谢，升高血中药物浓度。",
        },
        "key_explanations": {
            "Metformin 500 mg":    "早餐和晚餐各一片 —— 降血糖。",
            "Atorvastatin 20 mg":  "睡前一片 —— 降胆固醇。避免西柚汁。",
            "Aspirin 81 mg":       "每天一小片 —— 保护心脏。",
            "Bleeding/muscle pain":"告诉医生 —— 可能是副作用。",
        },
        "questions": [
            "前两周需要注意哪些副作用？",
            "如果漏服一剂，是想起来就补还是跳过？",
            "能和保健品或非处方药一起吃吗？",
            "多久后复查胆固醇和血糖看效果？",
            "服用二甲双胍或他汀时能喝酒吗？",
            "吃这些药需要监测肝肾吗？",
            "如果出现肌肉痛或异常出血怎么办？",
        ],
        "caregiver_summary": (
            "他/她现在服用三种药：二甲双胍每天两次随餐降血糖，阿托伐他汀每晚一次降胆固醇，"
            "每天一小片阿司匹林保护心脏。需避免西柚汁，如有肌肉痛或异常出血要告诉医生。"
        ),
        "caregiver_priorities": [
            "使用每日药盒或手机提醒，避免漏服。",
            "扔掉家中西柚汁并告知家人。",
            "每周询问有无肌肉痛、瘀青或胃不适。",
        ],
        "caregiver_warnings": [
            "严重肌肉痛或尿色加深 —— 当天联系医生。",
            "流血不止或黑便 —— 立即去急诊。",
            "严重恶心或神志不清 —— 立即拨打急救电话。",
        ],
    },
    "hi": {
        "title": "आपकी दवा की पर्ची — मेटफॉर्मिन, एटोरवास्टैटिन, एस्पिरिन",
        "summary": (
            "डॉक्टर ने तीन दवाएँ साथ लेने को कहा है। मेटफॉर्मिन शरीर को इंसुलिन बेहतर इस्तेमाल करने में मदद करती है "
            "और ब्लड शुगर कम करती है — नाश्ते और रात के खाने के साथ लें ताकि पेट को तकलीफ न हो। एटोरवास्टैटिन "
            "कोलेस्ट्रॉल कम करके दिल की रक्षा करती है — रात को लें। ग्रेपफ्रूट जूस न लें, क्योंकि वह दवा को ज़्यादा तेज़ "
            "कर देता है। कम डोज़ की एस्पिरिन दिल के दौरे या स्ट्रोक से बचाती है — दिन में एक बार। यदि कसरत के बिना "
            "मांसपेशी दर्द हो, अजीब नीले निशान या न रुकने वाला खून बहे, तो तुरंत डॉक्टर को बताएँ। 3 रिफिल मंज़ूर हैं।"
        ),
        "glossary": {
            "Metformin": "आम डायबिटीज़ दवा जो शुगर कम करती है पर बहुत कम नहीं।",
            "Atorvastatin": "स्टैटिन — कोलेस्ट्रॉल कम करने वाली दवा।",
            "Aspirin": "81 mg की छोटी डोज़, खून के थक्के रोकने में मदद।",
            "Statin": "दवाओं का समूह जो लीवर में कोलेस्ट्रॉल बनाना धीमा करती है।",
            "Grapefruit interaction": "ग्रेपफ्रूट जूस कुछ स्टैटिनों को पचने से रोकता है, दवा का असर ज़्यादा हो सकता है।",
        },
        "key_explanations": {
            "Metformin 500 mg":    "नाश्ते और रात के खाने के साथ एक-एक गोली — शुगर कम करती है।",
            "Atorvastatin 20 mg":  "रात को एक गोली — कोलेस्ट्रॉल कम करती है। ग्रेपफ्रूट से बचें।",
            "Aspirin 81 mg":       "हर दिन एक छोटी गोली — दिल की रक्षा।",
            "Bleeding/muscle pain":"डॉक्टर को बताएँ — ये साइड-इफ़ेक्ट के संकेत हो सकते हैं।",
        },
        "questions": [
            "पहले 2 हफ्ते कौन से साइड-इफ़ेक्ट पर ध्यान दूँ?",
            "खुराक छूटे तो ले लूँ या छोड़ दूँ?",
            "क्या इन्हें सप्लीमेंट या OTC दवा के साथ ले सकता हूँ?",
            "कोलेस्ट्रॉल और शुगर कब दोबारा जाँचें?",
            "क्या मेटफॉर्मिन या एटोरवास्टैटिन के साथ शराब पी सकते हैं?",
            "इनसे लिवर/किडनी पर नज़र रखनी है?",
            "मांसपेशी दर्द या असामान्य रक्तस्राव पर क्या करूँ?",
        ],
        "caregiver_summary": (
            "अब तीन दवाएँ: मेटफॉर्मिन खाने के साथ दिन में दो बार, एटोरवास्टैटिन रात में एक बार, "
            "और रोज़ छोटी एस्पिरिन। ग्रेपफ्रूट जूस से बचें और मांसपेशी दर्द/असामान्य रक्तस्राव पर डॉक्टर को बताएँ।"
        ),
        "caregiver_priorities": [
            "दवा बॉक्स या फ़ोन रिमाइंडर सेट करें ताकि खुराक न छूटे।",
            "घर से ग्रेपफ्रूट जूस हटाएँ और बाकी लोगों को बताएँ।",
            "हर हफ़्ते पूछें कि कोई दर्द, नीला निशान या पेट की परेशानी तो नहीं।",
        ],
        "caregiver_warnings": [
            "तेज़ मांसपेशी दर्द या गहरा पेशाब — आज ही डॉक्टर को फ़ोन करें।",
            "न रुकने वाला खून या काली लैटरी — आपातकाल जाएँ।",
            "तेज़ उलटी-सी या भ्रम — तुरंत एम्बुलेंस बुलाएँ।",
        ],
    },
    "ar": {
        "title": "وصفتك — ميتفورمين، أتورفاستاتين، أسبرين",
        "summary": (
            "وصف لك الطبيب ثلاثة أدوية تؤخذ معاً. الميتفورمين يساعد الجسم على استخدام الإنسولين ويخفض السكر — "
            "خذه مع الفطور والعشاء ليريح المعدة. الأتورفاستاتين يخفض الكوليسترول ويحمي القلب — خذه ليلاً. "
            "تجنّب عصير الجريب فروت لأنه يزيد تأثير الدواء. الأسبرين بجرعة منخفضة يقي من الجلطات — "
            "مرة واحدة يومياً. أخبر الطبيب فوراً إذا شعرت بألم عضلي دون سبب، كدمات غريبة أو نزف لا يتوقف."
        ),
        "glossary": {
            "Metformin": "دواء شائع للسكري يخفّض السكر دون أن ينزله كثيراً.",
            "Atorvastatin": "ستاتين — دواء يخفض الكوليسترول 'الضار' ويحمي القلب.",
            "Aspirin": "جرعة صغيرة (81 مج) تمنع التجلّط وتقي من نوبات القلب.",
            "Statin": "عائلة أدوية تقلّل إنتاج الكبد للكوليسترول.",
            "Grapefruit interaction": "الجريب فروت يعيق استقلاب بعض الستاتينات ويرفع مستوى الدواء في الدم.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "حبة مع الفطور وحبة مع العشاء — يخفض السكر.",
            "Atorvastatin 20 mg":  "حبة ليلاً — يخفّض الكوليسترول. لا عصير جريب فروت.",
            "Aspirin 81 mg":       "حبة صغيرة يومياً — تحمي القلب.",
            "Bleeding/muscle pain":"أخبر الطبيب — قد يكون أثر جانبي.",
        },
        "questions": [
            "ما الأعراض الجانبية التي أراقبها في أول أسبوعين؟",
            "إذا نسيت جرعة، هل آخذها أم أتخطّاها؟",
            "هل يمكن تناولها مع المكملات أو أدوية بدون وصفة؟",
            "متى نعيد فحص الكوليسترول والسكر لمعرفة التأثير؟",
            "هل الكحول آمن مع الميتفورمين أو الأتورفاستاتين؟",
            "هل أحتاج مراقبة الكبد والكلى؟",
            "ماذا أفعل عند ألم عضلي أو نزف غير معتاد؟",
        ],
        "caregiver_summary": (
            "يتناول الآن ثلاثة أدوية: ميتفورمين مرتين مع الطعام للسكر، أتورفاستاتين ليلاً للكوليسترول، "
            "وأسبرين صغير يومياً للقلب. يجب تجنب عصير الجريب فروت والإبلاغ فوراً عن ألم عضلي أو نزف."
        ),
        "caregiver_priorities": [
            "استخدم علبة أدوية يومية أو تنبيهاً على الهاتف لتجنب نسيان الجرعات.",
            "أخرج عصير الجريب فروت من البيت ونبّه الآخرين.",
            "اسأل كل أسبوع عن ألم العضلات، الكدمات، أو اضطراب المعدة.",
        ],
        "caregiver_warnings": [
            "ألم عضلي شديد أو بول داكن — اتصل بالطبيب اليوم.",
            "نزف لا يتوقف أو براز أسود — اذهب للطوارئ.",
            "غثيان شديد أو تشوش — اتصل بالطوارئ.",
        ],
    },
    "fr": {
        "title": "Votre ordonnance — metformine, atorvastatine, aspirine",
        "summary": (
            "Le médecin vous a prescrit trois médicaments à prendre ensemble. La metformine aide votre corps à "
            "mieux utiliser l'insuline et baisse la glycémie — à prendre avec le petit-déjeuner et le dîner pour "
            "ménager l'estomac. L'atorvastatine baisse le cholestérol et protège votre cœur — à prendre le soir. "
            "Évitez le jus de pamplemousse, qui peut rendre le comprimé trop fort. L'aspirine à faible dose aide "
            "à prévenir une crise cardiaque ou un AVC — une fois par jour. Signalez immédiatement au médecin "
            "toute douleur musculaire sans effort, tout bleu inhabituel ou tout saignement qui ne s'arrête pas."
        ),
        "glossary": {
            "Metformin": "Comprimé courant contre le diabète qui baisse la glycémie sans la faire trop descendre.",
            "Atorvastatin": "Une statine — baisse le 'mauvais' cholestérol et protège le cœur.",
            "Aspirin": "À faible dose (81 mg), empêche la formation de caillots.",
            "Statin": "Famille de médicaments qui réduisent la production de cholestérol par le foie.",
            "Grapefruit interaction": "Le pamplemousse bloque le métabolisme de certaines statines et augmente le taux du médicament.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "Un comprimé au petit-déj et un au dîner — baisse la glycémie.",
            "Atorvastatin 20 mg":  "Un comprimé le soir — baisse le cholestérol. Pas de pamplemousse.",
            "Aspirin 81 mg":       "Un petit comprimé chaque jour — protège le cœur.",
            "Bleeding/muscle pain":"À signaler — possibles effets secondaires.",
        },
        "questions": [
            "Quels effets secondaires surveiller les 2 premières semaines ?",
            "En cas d'oubli, je la prends dès que je me souviens ou je saute ?",
            "Puis-je les prendre avec des compléments ou médicaments sans ordonnance ?",
            "Dans combien de temps vérifier cholestérol et glycémie ?",
            "L'alcool est-il compatible avec la metformine ou l'atorvastatine ?",
            "Dois-je surveiller mon foie ou mes reins ?",
            "Que faire en cas de douleur musculaire ou saignement inhabituel ?",
        ],
        "caregiver_summary": (
            "Il/elle prend maintenant trois médicaments : metformine deux fois par jour aux repas pour la "
            "glycémie, atorvastatine le soir pour le cholestérol, et une petite aspirine quotidienne pour le "
            "cœur. Il faut éviter le pamplemousse et signaler douleur musculaire ou saignement inhabituel."
        ),
        "caregiver_priorities": [
            "Installer un pilulier ou un rappel téléphone.",
            "Retirer le jus de pamplemousse de la maison.",
            "Demander chaque semaine s'il y a douleur, bleus ou maux d'estomac.",
        ],
        "caregiver_warnings": [
            "Douleur musculaire sévère ou urine foncée — appeler le médecin aujourd'hui.",
            "Saignement qui ne s'arrête pas ou selles noires — aller aux urgences.",
            "Nausées intenses ou confusion — appeler le 15.",
        ],
    },
    "tl": {
        "title": "Iyong reseta — metformin, atorvastatin, aspirin",
        "summary": (
            "Nagbigay ang doktor mo ng tatlong gamot na sabay-sabay inumin. Ang metformin ay tumutulong gamitin "
            "nang maayos ang insulin at nagpapababa ng sugar — inumin kasama ang agahan at hapunan para hindi "
            "masakit ang tiyan. Ang atorvastatin ay nagpapababa ng kolesterol at nagpoprotekta sa puso — inumin "
            "sa gabi. Iwasan ang grapefruit juice dahil pinapalakas nito ang gamot. Ang low-dose aspirin ay "
            "pumipigil ng atake sa puso o stroke — isang beses sa araw. Sabihin agad sa doktor kung may pananakit "
            "ng kalamnan na hindi mula sa ehersisyo, kakaibang pasa, o dumudugo na hindi titigil."
        ),
        "glossary": {
            "Metformin": "Karaniwang gamot sa diabetes, nagpapababa ng sugar ngunit hindi sobrang baba.",
            "Atorvastatin": "Statin — gamot na nagpapababa ng 'masamang' kolesterol.",
            "Aspirin": "Sa 81 mg, nagpipigil ng pamumuo ng dugo at atake sa puso.",
            "Statin": "Pamilya ng gamot na nagpapabagal sa paggawa ng kolesterol sa atay.",
            "Grapefruit interaction": "Hinaharang ng grapefruit juice ang pag-proseso ng ilang statin, kaya tumataas ang antas ng gamot.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "Isang tableta kada agahan at hapunan — pababa ng sugar.",
            "Atorvastatin 20 mg":  "Isang tableta sa gabi — pababa ng kolesterol. Iwas sa grapefruit.",
            "Aspirin 81 mg":       "Maliit na tableta araw-araw — proteksyon sa puso.",
            "Bleeding/muscle pain":"Sabihin sa doktor — maaaring side effect.",
        },
        "questions": [
            "Anong side effects ang dapat bantayan sa unang 2 linggo?",
            "Kung nakalimutan, iinumin ko pa ba o laktawan na?",
            "Pwede ko bang inumin kasama ang supplement o OTC na gamot?",
            "Kailan natin uulitin ang lab ng kolesterol at sugar?",
            "Pwede bang uminom ng alak kasama ang metformin/atorvastatin?",
            "Kailangang bantayan ang atay o kidney?",
            "Ano gagawin kapag may pananakit ng kalamnan o pagdurugo?",
        ],
        "caregiver_summary": (
            "Iniinom niya ngayon ang tatlong gamot: metformin dalawang beses araw-araw kasama ng kain, "
            "atorvastatin isang beses sa gabi, at isang maliit na aspirin araw-araw. Iwasan ang grapefruit "
            "juice at iulat agad ang pananakit ng kalamnan o kakaibang pagdurugo."
        ),
        "caregiver_priorities": [
            "Gumamit ng pill box o phone reminder para hindi malimutan.",
            "Itapon ang grapefruit juice at sabihan ang kasama sa bahay.",
            "Tanungin linggo-linggo ang pananakit, pasa, o sakit ng tiyan.",
        ],
        "caregiver_warnings": [
            "Matinding pananakit ng kalamnan o maitim na ihi — tawagan agad ang doktor.",
            "Hindi titigil na pagdurugo o maitim na dumi — pumunta sa ER.",
            "Matinding alibadbad o guluhan — tawagan ang 911.",
        ],
    },
    "vi": {
        "title": "Đơn thuốc — metformin, atorvastatin, aspirin",
        "summary": (
            "Bác sĩ kê ba thuốc dùng cùng nhau. Metformin giúp cơ thể dùng insulin tốt hơn và hạ đường huyết — "
            "uống cùng bữa sáng và tối để dạ dày dễ chịu. Atorvastatin hạ cholesterol và bảo vệ tim — uống buổi "
            "tối. Tránh nước ép bưởi chùm vì làm thuốc quá mạnh. Aspirin liều thấp giúp phòng nhồi máu cơ tim/"
            "đột quỵ — một lần mỗi ngày. Báo bác sĩ ngay nếu có đau cơ không do tập luyện, bầm tím bất thường "
            "hoặc chảy máu không cầm."
        ),
        "glossary": {
            "Metformin": "Thuốc tiểu đường phổ biến, hạ đường huyết mà không xuống quá thấp.",
            "Atorvastatin": "Statin — thuốc hạ cholesterol xấu và bảo vệ tim.",
            "Aspirin": "Liều thấp (81 mg) giúp ngừa cục máu đông, ngừa nhồi máu cơ tim.",
            "Statin": "Nhóm thuốc giảm sản xuất cholesterol ở gan.",
            "Grapefruit interaction": "Nước ép bưởi chùm ngăn gan chuyển hoá một số statin, làm tăng nồng độ thuốc.",
        },
        "key_explanations": {
            "Metformin 500 mg":    "Một viên với bữa sáng và bữa tối — hạ đường huyết.",
            "Atorvastatin 20 mg":  "Một viên buổi tối — hạ cholesterol. Tránh bưởi chùm.",
            "Aspirin 81 mg":       "Một viên nhỏ mỗi ngày — bảo vệ tim.",
            "Bleeding/muscle pain":"Báo bác sĩ — có thể là tác dụng phụ.",
        },
        "questions": [
            "Tác dụng phụ nào cần theo dõi trong 2 tuần đầu?",
            "Quên liều thì uống bù hay bỏ qua?",
            "Có thể dùng cùng thực phẩm chức năng hay thuốc không kê đơn không?",
            "Khi nào kiểm tra lại cholesterol và đường huyết?",
            "Uống rượu có được khi dùng metformin/atorvastatin?",
            "Có cần theo dõi gan, thận khi uống các thuốc này?",
            "Phải làm gì khi đau cơ hoặc chảy máu bất thường?",
        ],
        "caregiver_summary": (
            "Người thân của bạn nay dùng ba thuốc: metformin 2 lần/ngày cùng bữa ăn cho đường huyết, "
            "atorvastatin một lần buổi tối cho cholesterol, aspirin nhỏ mỗi ngày cho tim. "
            "Tránh nước ép bưởi chùm và báo ngay nếu có đau cơ hoặc chảy máu bất thường."
        ),
        "caregiver_priorities": [
            "Dùng hộp chia thuốc hoặc nhắc điện thoại để không quên liều.",
            "Bỏ nước ép bưởi chùm và nhắc cả nhà.",
            "Hỏi thăm hằng tuần về đau cơ, bầm tím hoặc khó chịu dạ dày.",
        ],
        "caregiver_warnings": [
            "Đau cơ dữ dội hoặc nước tiểu sẫm màu — gọi bác sĩ trong ngày.",
            "Chảy máu không cầm hoặc phân đen — đến cấp cứu.",
            "Buồn nôn nặng hoặc lú lẫn — gọi cấp cứu.",
        ],
    },
}


SAMPLES_META = [
    {
        "id": "sample-lab",
        "title": "Lab Report (Lipid + CBC)",
        "type": "lab_report",
        "thumbnail_url": "/samples/lab_report.svg",
        "description": "A realistic blood panel with cholesterol, sugar, and CBC results.",
        "extracted_text": LAB_EXTRACTED_TEXT,
        "key_values_struct": LAB_KEY_VALUES_STRUCT,
        "text_block": LAB_TEXT,
    },
    {
        "id": "sample-discharge",
        "title": "Discharge Summary (Pneumonia)",
        "type": "discharge",
        "thumbnail_url": "/samples/discharge.svg",
        "description": "A hospital discharge summary after a pneumonia admission.",
        "extracted_text": DISCHARGE_EXTRACTED_TEXT,
        "key_values_struct": DISCHARGE_KEY_VALUES_STRUCT,
        "text_block": DISCHARGE_TEXT,
    },
    {
        "id": "sample-rx",
        "title": "Prescription (3 meds)",
        "type": "prescription",
        "thumbnail_url": "/samples/prescription.svg",
        "description": "A new prescription for metformin, atorvastatin, and aspirin.",
        "extracted_text": RX_EXTRACTED_TEXT,
        "key_values_struct": RX_KEY_VALUES_STRUCT,
        "text_block": RX_TEXT,
    },
]

SAMPLES_BY_ID = {s["id"]: s for s in SAMPLES_META}


def list_samples():
    return [
        {
            "id": s["id"],
            "title": s["title"],
            "type": s["type"],
            "thumbnail_url": s["thumbnail_url"],
            "description": s["description"],
        }
        for s in SAMPLES_META
    ]


def get_sample(sample_id: str):
    return SAMPLES_BY_ID.get(sample_id)


def detect_sample_from_text(text: str):
    """Very simple heuristic: look for known markers from each sample's extracted text."""
    t = (text or "").lower()
    if "ldl cholesterol" in t and "hemoglobin a1c" in t:
        return SAMPLES_BY_ID["sample-lab"]
    if "discharge summary" in t or "pneumonia" in t:
        return SAMPLES_BY_ID["sample-discharge"]
    if "metformin" in t and "atorvastatin" in t:
        return SAMPLES_BY_ID["sample-rx"]
    return None


def build_briefing_for_sample(sample, language: str) -> Dict[str, Any]:
    """Assemble a full briefing dict for a sample in the requested language."""
    lang = language if language in SUPPORTED_LANGUAGES else "en"
    block = sample["text_block"].get(lang) or sample["text_block"]["en"]
    kv_struct = sample["key_values_struct"]
    key_values = []
    for kv in kv_struct:
        key_values.append({
            **kv,
            "plain_explanation": block["key_explanations"].get(kv["term"], ""),
        })
    glossary = [{"term": t, "definition": d} for t, d in block["glossary"].items()]
    return {
        "language": lang,
        "summary": block["summary"],
        "glossary": glossary,
        "key_values": key_values,
        "questions": block["questions"],
        "caregiver_summary": block["caregiver_summary"],
        "caregiver_priorities": block["caregiver_priorities"],
        "caregiver_warnings": block["caregiver_warnings"],
        "reading_level": READING_LEVEL.get(lang, "6th grade"),
        "title": block["title"],
    }


def build_default_briefing(language: str, extracted_text: str = "") -> Dict[str, Any]:
    """Fallback briefing when we can't match a sample — keeps the API stable."""
    sample = detect_sample_from_text(extracted_text)
    if sample:
        return build_briefing_for_sample(sample, language)
    # Generic safe fallback in English-style structure (still localized headers).
    lang = language if language in SUPPORTED_LANGUAGES else "en"
    generic = {
        "en": {
            "summary": (
                "We pulled the readable text from your document but it doesn't match a known format. "
                "Your care team can walk you through the specific details. In general, any values marked "
                "'high', 'low', or 'abnormal' should be discussed with a doctor, especially if they show up "
                "more than once across your results."
            ),
            "questions": [
                "Can you go through each line of this document and tell me what is normal or not?",
                "Which findings, if any, need follow-up in the next few weeks?",
                "Are there lifestyle changes that could help the most important numbers?",
                "Should any medicines be added or changed because of these results?",
                "When should I repeat this test to see if anything has improved?",
            ],
            "caregiver_summary": "We couldn't identify every detail on this document. Please review it with the care team and ask which items need action.",
            "caregiver_priorities": [
                "Schedule a visit with the primary doctor.",
                "Bring this document and any prior results.",
                "Make a list of questions before the appointment.",
            ],
            "caregiver_warnings": [
                "Severe pain, chest pain, trouble breathing — call 911.",
                "Sudden weakness or confusion — call 911.",
                "Any new or worsening symptom should be reported promptly.",
            ],
        }
    }
    block = generic["en"]
    return {
        "language": lang,
        "summary": block["summary"],
        "glossary": [],
        "key_values": [],
        "questions": block["questions"],
        "caregiver_summary": block["caregiver_summary"],
        "caregiver_priorities": block["caregiver_priorities"],
        "caregiver_warnings": block["caregiver_warnings"],
        "reading_level": READING_LEVEL.get(lang, "6th grade"),
        "title": "Your document",
    }


def answer_question(briefing: Dict[str, Any], question: str, language: str) -> str:
    """Simple context-grounded answer using briefing data (mock mode)."""
    lang = language if language in SUPPORTED_LANGUAGES else "en"
    q = (question or "").lower()

    # Try to find a matching key value / glossary term and cite it.
    for kv in briefing.get("key_values", []):
        term = kv.get("term", "").lower()
        if term and (term in q or term.split()[0] in q):
            return f"{kv['term']}: {kv.get('value','')} (reference {kv.get('reference_range','—')}). {kv.get('plain_explanation','')}"
    for g in briefing.get("glossary", []):
        if g.get("term", "").lower() in q:
            return f"{g['term']} — {g['definition']}"

    # Language-localized fallback answers with a grounded nudge.
    base = {
        "en": "Based on your document: {summary} If you'd like, ask me about a specific number or term.",
        "es": "Según su documento: {summary} Si quiere, pregúnteme por un valor o término específico.",
        "zh": "根据您的文档：{summary} 如果愿意，可以问我某个具体数值或术语。",
        "hi": "आपके दस्तावेज़ के अनुसार: {summary} आप किसी विशेष मान या शब्द के बारे में पूछ सकते हैं।",
        "ar": "استناداً إلى مستندك: {summary} يمكنك سؤالي عن قيمة أو مصطلح محدد.",
        "fr": "D'après votre document : {summary} N'hésitez pas à me poser une question précise.",
        "tl": "Ayon sa iyong dokumento: {summary} Maaari kang magtanong tungkol sa isang tiyak na halaga o termino.",
        "vi": "Theo tài liệu của bạn: {summary} Bạn có thể hỏi về một giá trị hoặc thuật ngữ cụ thể.",
    }
    template = base.get(lang, base["en"])
    short_summary = (briefing.get("summary") or "").split(". ")[0] + "."
    return template.format(summary=short_summary)
