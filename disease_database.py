"""
Disease Database Module
Contains disease information and symptom mappings for disease detection
"""

# Comprehensive disease database with symptoms
DISEASE_DATABASE = {
    "Common Cold": {
        "symptoms": [
            "runny nose", "sneezing", "sore throat", "cough",
            "mild headache", "fatigue", "nasal congestion"
        ],
        "description": "A viral infection of the upper respiratory tract",
        "severity": "mild",
        "recommendations": [
            "Rest and stay hydrated",
            "Use over-the-counter cold medications",
            "Gargle with warm salt water for sore throat",
            "Usually resolves within 7-10 days"
        ]
    },
    "Influenza (Flu)": {
        "symptoms": [
            "high fever", "chills", "muscle aches", "headache",
            "fatigue", "cough", "sore throat", "body aches"
        ],
        "description": "A viral infection that attacks the respiratory system",
        "severity": "moderate",
        "recommendations": [
            "Rest and drink plenty of fluids",
            "Consider antiviral medications within 48 hours",
            "Take fever reducers as needed",
            "Seek medical attention if symptoms worsen"
        ]
    },
    "COVID-19": {
        "symptoms": [
            "fever", "cough", "shortness of breath", "fatigue",
            "loss of taste", "loss of smell", "body aches", "headache",
            "sore throat", "congestion"
        ],
        "description": "Respiratory illness caused by SARS-CoV-2 virus",
        "severity": "moderate to severe",
        "recommendations": [
            "Get tested for COVID-19",
            "Isolate from others",
            "Monitor oxygen levels",
            "Seek immediate medical care if breathing difficulty occurs"
        ]
    },
    "Migraine": {
        "symptoms": [
            "severe headache", "nausea", "vomiting", "sensitivity to light",
            "sensitivity to sound", "visual disturbances", "dizziness"
        ],
        "description": "A neurological condition causing intense headaches",
        "severity": "moderate",
        "recommendations": [
            "Rest in a quiet, dark room",
            "Apply cold compress to forehead",
            "Take prescribed migraine medication",
            "Identify and avoid triggers"
        ]
    },
    "Allergic Rhinitis": {
        "symptoms": [
            "sneezing", "runny nose", "itchy eyes", "watery eyes",
            "nasal congestion", "itchy nose", "postnasal drip"
        ],
        "description": "Allergic reaction affecting the nose and eyes",
        "severity": "mild",
        "recommendations": [
            "Avoid allergen triggers",
            "Use antihistamine medications",
            "Consider nasal corticosteroid sprays",
            "Keep windows closed during high pollen seasons"
        ]
    },
    "Gastroenteritis": {
        "symptoms": [
            "diarrhea", "vomiting", "nausea", "stomach cramps",
            "abdominal pain", "fever", "dehydration"
        ],
        "description": "Inflammation of the digestive tract, often called stomach flu",
        "severity": "moderate",
        "recommendations": [
            "Stay hydrated with clear fluids",
            "Eat bland foods (BRAT diet)",
            "Rest and avoid solid foods initially",
            "Seek medical help if symptoms persist beyond 3 days"
        ]
    },
    "Bronchitis": {
        "symptoms": [
            "persistent cough", "mucus production", "fatigue",
            "shortness of breath", "chest discomfort", "mild fever"
        ],
        "description": "Inflammation of the bronchial tubes",
        "severity": "moderate",
        "recommendations": [
            "Rest and drink plenty of fluids",
            "Use a humidifier",
            "Avoid irritants like smoke",
            "Consult doctor if symptoms persist beyond 3 weeks"
        ]
    },
    "Pneumonia": {
        "symptoms": [
            "high fever", "chest pain", "cough with phlegm",
            "shortness of breath", "fatigue", "chills", "rapid breathing"
        ],
        "description": "Infection that inflames air sacs in one or both lungs",
        "severity": "severe",
        "recommendations": [
            "Seek immediate medical attention",
            "Antibiotics may be required",
            "Rest and stay hydrated",
            "Hospital care may be necessary for severe cases"
        ]
    },
    "Sinusitis": {
        "symptoms": [
            "facial pain", "nasal congestion", "thick nasal discharge",
            "headache", "reduced sense of smell", "cough", "tooth pain"
        ],
        "description": "Inflammation of the sinuses",
        "severity": "mild to moderate",
        "recommendations": [
            "Use nasal saline irrigation",
            "Apply warm compresses to face",
            "Stay hydrated",
            "Consider decongestants or antibiotics if bacterial"
        ]
    },
    "Asthma Attack": {
        "symptoms": [
            "wheezing", "shortness of breath", "chest tightness",
            "coughing", "difficulty breathing", "rapid breathing"
        ],
        "description": "Airways become inflamed and narrow",
        "severity": "moderate to severe",
        "recommendations": [
            "Use rescue inhaler immediately",
            "Sit upright and stay calm",
            "Seek emergency care if symptoms don't improve",
            "Follow asthma action plan"
        ]
    },
    "Urinary Tract Infection": {
        "symptoms": [
            "burning urination", "frequent urination", "cloudy urine",
            "strong urge to urinate", "pelvic pain", "blood in urine"
        ],
        "description": "Infection in any part of the urinary system",
        "severity": "mild to moderate",
        "recommendations": [
            "Drink plenty of water",
            "See doctor for antibiotics",
            "Avoid caffeine and alcohol",
            "Use heating pad for discomfort"
        ]
    },
    "Hypertension": {
        "symptoms": [
            "headache", "dizziness", "blurred vision", "chest pain",
            "shortness of breath", "nosebleeds"
        ],
        "description": "High blood pressure condition",
        "severity": "moderate to severe",
        "recommendations": [
            "Regular blood pressure monitoring",
            "Take prescribed medications",
            "Reduce sodium intake",
            "Exercise regularly and maintain healthy weight"
        ]
    },
    "Diabetes (Type 2)": {
        "symptoms": [
            "increased thirst", "frequent urination", "extreme hunger",
            "unexplained weight loss", "fatigue", "blurred vision",
            "slow healing wounds", "frequent infections"
        ],
        "description": "Metabolic disorder affecting blood sugar regulation",
        "severity": "moderate to severe",
        "recommendations": [
            "Monitor blood glucose levels",
            "Follow prescribed medication regimen",
            "Maintain healthy diet and exercise",
            "Regular medical checkups"
        ]
    },
    "Anxiety Disorder": {
        "symptoms": [
            "excessive worry", "restlessness", "fatigue", "difficulty concentrating",
            "irritability", "muscle tension", "sleep disturbance", "rapid heartbeat"
        ],
        "description": "Mental health condition characterized by excessive worry",
        "severity": "mild to moderate",
        "recommendations": [
            "Practice relaxation techniques",
            "Consider therapy or counseling",
            "Regular exercise",
            "Consult mental health professional if symptoms persist"
        ]
    },
    "Food Poisoning": {
        "symptoms": [
            "nausea", "vomiting", "diarrhea", "abdominal cramps",
            "fever", "weakness", "loss of appetite"
        ],
        "description": "Illness caused by consuming contaminated food",
        "severity": "mild to moderate",
        "recommendations": [
            "Stay hydrated with clear fluids",
            "Rest and avoid solid foods initially",
            "Gradually reintroduce bland foods",
            "Seek medical help if severe symptoms or dehydration"
        ]
    },
    "Strep Throat": {
        "symptoms": [
            "severe sore throat", "painful swallowing", "fever",
            "red tonsils", "swollen lymph nodes", "headache", "rash"
        ],
        "description": "Bacterial infection of the throat",
        "severity": "moderate",
        "recommendations": [
            "See doctor for throat culture test",
            "Take prescribed antibiotics",
            "Rest and drink warm fluids",
            "Gargle with warm salt water"
        ]
    },
    "Anemia": {
        "symptoms": [
            "fatigue", "weakness", "pale skin", "shortness of breath",
            "dizziness", "cold hands and feet", "irregular heartbeat"
        ],
        "description": "Condition with insufficient healthy red blood cells",
        "severity": "mild to moderate",
        "recommendations": [
            "Increase iron-rich foods in diet",
            "Take iron supplements if prescribed",
            "Get blood tests to determine cause",
            "Follow up with healthcare provider"
        ]
    },
    "Chickenpox": {
        "symptoms": [
            "itchy rash", "red spots", "blisters", "fever",
            "fatigue", "loss of appetite", "headache"
        ],
        "description": "Highly contagious viral infection",
        "severity": "mild to moderate",
        "recommendations": [
            "Use calamine lotion for itching",
            "Take antihistamines",
            "Avoid scratching blisters",
            "Isolate from others to prevent spread"
        ]
    },
    "Conjunctivitis (Pink Eye)": {
        "symptoms": [
            "red eyes", "itchy eyes", "discharge from eyes",
            "tearing", "crusty eyelids", "sensitivity to light"
        ],
        "description": "Inflammation of the eye's outer membrane",
        "severity": "mild",
        "recommendations": [
            "Use antibiotic eye drops if bacterial",
            "Apply warm compresses",
            "Avoid touching eyes",
            "Don't share towels or pillows"
        ]
    },
    "Dehydration": {
        "symptoms": [
            "extreme thirst", "dry mouth", "dark urine",
            "dizziness", "fatigue", "confusion", "rapid heartbeat"
        ],
        "description": "Excessive loss of body fluids",
        "severity": "mild to severe",
        "recommendations": [
            "Drink water or electrolyte solutions",
            "Avoid caffeine and alcohol",
            "Rest in cool environment",
            "Seek medical help if severe symptoms"
        ]
    }
}


def get_all_symptoms():
    """Get a sorted list of all unique symptoms in the database"""
    all_symptoms = set()
    for disease in DISEASE_DATABASE.values():
        all_symptoms.update(disease["symptoms"])
    return sorted(list(all_symptoms))


def get_disease_info(disease_name):
    """Get detailed information about a specific disease"""
    return DISEASE_DATABASE.get(disease_name, None)


def get_all_diseases():
    """Get list of all diseases in the database"""
    return list(DISEASE_DATABASE.keys())
