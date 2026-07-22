from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def detect_symptom(user_input):
    text = user_input.lower()

    symptoms = {
        "greeting": ["hello", "hi", "hey", "नमस्ते", "हेलो", "नमस्कार"],
        "fever_cough": ["fever cough", "fever and cough", "बुखार और खांसी", "ताप आणि खोकला"],
        "fever": ["fever", "बुखार", "ताप"],
        "cough": ["cough", "खांसी", "खोकला"],
        "cold": ["cold", "सर्दी", "थंडी"],
        "headache": ["headache", "सिरदर्द", "डोकेदुखी"],
        "vomiting": ["vomiting", "उल्टी", "ओकारी"],
        "stomach_pain": ["stomach pain", " पेट दर्द", "पोटदुखी", "पोट दुखत आहे"],
        "weakness": ["weakness", "कमजोरी", "अशक्तपणा"],
        "body_pain": ["body pain", "शरीर दर्द", "अंगदुखी"],
        "sore_throat": ["sore throat", "throat pain", "गले में दर्द", "घसा दुखणे"],
        "chest_pain": ["chest pain", "सीने में दर्द", "छातीत दुखणे"],
        "breathing_problem": ["breathing problem", "shortness of breath", "सांस लेने में तकलीफ", "श्वास घेण्यास त्रास"],
        "dizziness": ["dizziness", "चक्कर", "गरगरणे"],
        "skin_rash": ["skin rash", "itching", "त्वचा पर दाने", "खाज", "पुरळ"],
        "urine_problem": ["burning urination", "urine infection", "पेशाब में जलन", "लघवीला जळजळ"],
        "back_pain": ["back pain", "कमर दर्द", "पाठदुखी"],
        "joint_pain": ["joint pain", "जोड़ों में दर्द", "सांधेदुखी"],
        "tooth_pain": ["tooth pain", "toothache", "दांत दर्द", "दातदुखी"],
        "ear_pain": ["ear pain", "कान दर्द", "कान दुखणे"],
        "eye_pain": ["eye pain", "red eyes", "आंख दर्द", "लाल आंख", "डोळे दुखणे", "डोळे लाल"],
        "medicine": ["medicine", "tablet", "दवा", "गोळी", "औषध"],
        "bye": ["bye", "stop", "exit", "अलविदा", "बंद", "थांबा"]
    }

    for key, words in symptoms.items():
        for word in words:
            if word in text:
                return key
    return "unknown"


def get_response(symptom, language):
    responses = {
        "greeting": {
            "en": "Hello! Please tell me your symptoms so I can guide you.",
            "hi": "नमस्ते! कृपया अपने लक्षण बताइए, मैं आपकी मदद करूंगा।",
            "mr": "नमस्कार! कृपया तुमची लक्षणे सांगा, मी तुम्हाला मार्गदर्शन करीन."
        },
        "fever_cough": {
            "en": "You may have flu or viral fever. Please take rest, drink plenty of water, and consult a doctor if needed.",
            "hi": "आपको फ्लू या वायरल बुखार हो सकता है। कृपया आराम करें, ज्यादा पानी पिएं और जरूरत हो तो डॉक्टर से सलाह लें।",
            "mr": "तुम्हाला फ्लू किंवा व्हायरल ताप असू शकतो. कृपया विश्रांती घ्या, भरपूर पाणी प्या आणि गरज असल्यास डॉक्टरांचा सल्ला घ्या."
        },
        "fever": {
            "en": "You may have fever. Drink water, take rest, and check your temperature regularly.",
            "hi": "आपको बुखार हो सकता है। पानी पिएं, आराम करें और अपना तापमान जांचते रहें।",
            "mr": "तुम्हाला ताप असू शकतो. पाणी प्या, विश्रांती घ्या आणि तापमान तपासा."
        },
        "cough": {
            "en": "Cough may be due to cold, throat infection, or allergy. Drink warm water and take rest.",
            "hi": "खांसी सर्दी, गले के संक्रमण या एलर्जी के कारण हो सकती है। गर्म पानी पिएं और आराम करें।",
            "mr": "खोकला सर्दी, घशातील संसर्ग किंवा ऍलर्जीमुळे असू शकतो. कोमट पाणी प्या आणि विश्रांती घ्या."
        },
        "cold": {
            "en": "You may have a common cold. Take proper rest and stay hydrated.",
            "hi": "आपको सामान्य सर्दी हो सकती है। अच्छी तरह आराम करें और पानी पिएं।",
            "mr": "तुम्हाला सामान्य सर्दी असू शकते. पुरेशी विश्रांती घ्या आणि पाणी प्या."
        },
        "headache": {
            "en": "Headache may be caused by stress, weakness, fever, or lack of sleep. Please rest and drink water.",
            "hi": "सिरदर्द तनाव, कमजोरी, बुखार या नींद की कमी के कारण हो सकता है। कृपया आराम करें और पानी पिएं।",
            "mr": "डोकेदुखी ताण, अशक्तपणा, ताप किंवा झोपेच्या कमतरतेमुळे होऊ शकते. कृपया विश्रांती घ्या आणि पाणी प्या."
        },
        "vomiting": {
            "en": "Vomiting may indicate infection, food poisoning, or stomach upset. Drink ORS or water and consult a doctor if it continues.",
            "hi": "उल्टी संक्रमण, फूड पॉइजनिंग या पेट खराब होने का संकेत हो सकती है। ORS या पानी पिएं और समस्या जारी रहे तो डॉक्टर से सलाह लें।",
            "mr": "ओकारी संसर्ग, अन्नातून विषबाधा किंवा पोट बिघडल्याचे लक्षण असू शकते. ORS किंवा पाणी प्या आणि समस्या सुरू राहिल्यास डॉक्टरांचा सल्ला घ्या."
        },
        "stomach_pain": {
            "en": "Stomach pain may be caused by gas, indigestion, or infection. Eat light food and take rest.",
            "hi": "पेट दर्द गैस, अपच या संक्रमण के कारण हो सकता है। हल्का भोजन करें और आराम करें।",
            "mr": "पोटदुखी गॅस, अपचन किंवा संसर्गामुळे होऊ शकते. हलके अन्न खा आणि विश्रांती घ्या."
        },
        "weakness": {
            "en": "Weakness may be caused by low nutrition, dehydration, or fever. Take healthy food and proper rest.",
            "hi": "कमजोरी कम पोषण, पानी की कमी या बुखार के कारण हो सकती है। पौष्टिक भोजन करें और आराम करें।",
            "mr": "अशक्तपणा कमी पोषण, पाण्याची कमतरता किंवा तापामुळे असू शकतो. पौष्टिक आहार घ्या आणि विश्रांती घ्या."
        },
        "body_pain": {
            "en": "Body pain may occur due to weakness, fever, or viral infection. Take rest and drink enough water.",
            "hi": "शरीर दर्द कमजोरी, बुखार या वायरल संक्रमण के कारण हो सकता है। आराम करें और पर्याप्त पानी पिएं।",
            "mr": "अंगदुखी अशक्तपणा, ताप किंवा व्हायरल संसर्गामुळे होऊ शकते. विश्रांती घ्या आणि पुरेसे पाणी प्या."
        },
        "sore_throat": {
            "en": "Sore throat may be due to throat infection or cold. Drink warm water and avoid cold foods.",
            "hi": "गले में दर्द गले के संक्रमण या सर्दी के कारण हो सकता है। गर्म पानी पिएं और ठंडी चीजों से बचें।",
            "mr": "घसा दुखणे घशातील संसर्ग किंवा सर्दीमुळे असू शकते. कोमट पाणी प्या आणि थंड पदार्थ टाळा."
        },
        "chest_pain": {
            "en": "Chest pain can be serious. Please seek medical help immediately.",
            "hi": "सीने में दर्द गंभीर हो सकता है। कृपया तुरंत डॉक्टर से संपर्क करें।",
            "mr": "छातीत दुखणे गंभीर असू शकते. कृपया तात्काळ डॉक्टरांचा सल्ला घ्या."
        },
        "breathing_problem": {
            "en": "Breathing problem may be serious. Please consult a doctor immediately.",
            "hi": "सांस लेने में तकलीफ गंभीर हो सकती है। कृपया तुरंत डॉक्टर से सलाह लें।",
            "mr": "श्वास घेण्यास त्रास गंभीर असू शकतो. कृपया तात्काळ डॉक्टरांचा सल्ला घ्या."
        },
        "dizziness": {
            "en": "Dizziness may happen due to weakness, low blood pressure, or dehydration. Sit down, drink water, and take rest.",
            "hi": "चक्कर कमजोरी, लो ब्लड प्रेशर या पानी की कमी से आ सकता है। बैठ जाएं, पानी पिएं और आराम करें।",
            "mr": "गरगरणे अशक्तपणा, कमी रक्तदाब किंवा पाण्याच्या कमतरतेमुळे होऊ शकते. बसा, पाणी प्या आणि विश्रांती घ्या."
        },
        "skin_rash": {
            "en": "Skin rash or itching may be due to allergy or infection. Keep the area clean and consult a doctor if it increases.",
            "hi": "त्वचा पर दाने या खुजली एलर्जी या संक्रमण के कारण हो सकती है। जगह साफ रखें और बढ़ने पर डॉक्टर से संपर्क करें।",
            "mr": "पुरळ किंवा खाज ऍलर्जी किंवा संसर्गामुळे असू शकते. जागा स्वच्छ ठेवा आणि वाढल्यास डॉक्टरांचा सल्ला घ्या."
        },
        "urine_problem": {
            "en": "Burning urination may indicate urine infection. Drink more water and consult a doctor.",
            "hi": "पेशाब में जलन यूरिन संक्रमण का संकेत हो सकती है। ज्यादा पानी पिएं और डॉक्टर से सलाह लें।",
            "mr": "लघवीला जळजळ होणे मूत्रसंसर्गाचे लक्षण असू शकते. जास्त पाणी प्या आणि डॉक्टरांचा सल्ला घ्या."
        },
        "back_pain": {
            "en": "Back pain may be due to strain, weakness, or posture issues. Take rest and avoid heavy work.",
            "hi": "कमर दर्द खिंचाव, कमजोरी या गलत बैठने के कारण हो सकता है। आराम करें और भारी काम से बचें।",
            "mr": "पाठदुखी ताण, अशक्तपणा किंवा चुकीच्या बसण्यामुळे होऊ शकते. विश्रांती घ्या आणि जड काम टाळा."
        },
        "joint_pain": {
            "en": "Joint pain may be caused by weakness, arthritis, or fever. Take rest and consult a doctor if it continues.",
            "hi": "जोड़ों में दर्द कमजोरी, गठिया या बुखार के कारण हो सकता है। आराम करें और दर्द जारी रहे तो डॉक्टर से सलाह लें।",
            "mr": "सांधेदुखी अशक्तपणा, संधिवात किंवा तापामुळे होऊ शकते. विश्रांती घ्या आणि वेदना सुरू राहिल्यास डॉक्टरांचा सल्ला घ्या."
        },
        "tooth_pain": {
            "en": "Tooth pain may be due to cavity or infection. Please consult a dentist.",
            "hi": "दांत दर्द कैविटी या संक्रमण के कारण हो सकता है। कृपया दंत चिकित्सक से संपर्क करें।",
            "mr": "दातदुखी किड किंवा संसर्गामुळे होऊ शकते. कृपया दंतचिकित्सकांचा सल्ला घ्या."
        },
        "ear_pain": {
            "en": "Ear pain may be caused by infection. Avoid putting anything in the ear and consult a doctor.",
            "hi": "कान दर्द संक्रमण के कारण हो सकता है। कान में कुछ भी न डालें और डॉक्टर से सलाह लें।",
            "mr": "कान दुखणे संसर्गामुळे होऊ शकते. कानात काहीही घालू नका आणि डॉक्टरांचा सल्ला घ्या."
        },
        "eye_pain": {
            "en": "Eye pain or red eyes may be due to infection or irritation. Wash with clean water and consult a doctor if needed.",
            "hi": "आंख दर्द या लाल आंख संक्रमण या जलन के कारण हो सकती है। साफ पानी से धोएं और जरूरत हो तो डॉक्टर से सलाह लें।",
            "mr": "डोळे दुखणे किंवा डोळे लाल होणे संसर्ग किंवा चिडचिडीमुळे होऊ शकते. स्वच्छ पाण्याने धुवा आणि गरज असल्यास डॉक्टरांचा सल्ला घ्या."
        },
        "medicine": {
            "en": "I can provide only basic guidance. Please consult a doctor before taking any medicine.",
            "hi": "मैं केवल सामान्य मार्गदर्शन दे सकता हूँ। कोई भी दवा लेने से पहले डॉक्टर से सलाह लें।",
            "mr": "मी फक्त प्राथमिक मार्गदर्शन देऊ शकतो. कोणतेही औषध घेण्यापूर्वी डॉक्टरांचा सल्ला घ्या."
        },
        "bye": {
            "en": "Thank you for using Rural Health Chatbot. Stay healthy.",
            "hi": "रूरल हेल्थ चैटबॉट का उपयोग करने के लिए धन्यवाद। स्वस्थ रहें।",
            "mr": "रूरल हेल्थ चॅटबॉट वापरल्याबद्दल धन्यवाद. निरोगी रहा."
        },
        "unknown": {
            "en": "I did not understand completely. Please tell me symptoms like fever, cough, headache, vomiting, stomach pain, or weakness.",
            "hi": "मैं पूरी तरह समझ नहीं पाया। कृपया बुखार, खांसी, सिरदर्द, उल्टी, पेट दर्द या कमजोरी जैसे लक्षण बताएं।",
            "mr": "मला पूर्णपणे समजले नाही. कृपया ताप, खोकला, डोकेदुखी, ओकारी, पोटदुखी किंवा अशक्तपणा यासारखी लक्षणे सांगा."
        }
    }

    return responses.get(symptom, responses["unknown"]).get(language, responses["unknown"]["en"])


@app.route("/")
def home():
    return "Multilingual Rural Health Chatbot Backend is Running"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    language = data.get("language", "en")

    symptom = detect_symptom(user_message)
    reply = get_response(symptom, language)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)