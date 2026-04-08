# import os
# import pickle
# import streamlit as st
# from streamlit_option_menu import option_menu
# import google.generativeai as genai

# api_key = "AIzaSyBy9QWwda5MMMoh1OvTkMVYFqf3jSLE73I"
# genai.configure(api_key=api_key)

# # Set page configuration
# st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕️")

# # Load the saved models
# diabetes_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/diabetes_model.sav', 'rb'))
# heart_disease_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/heart_disease_model.sav', 'rb'))
# parkinsons_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/parkinsons_model.sav', 'rb'))

# # Sidebar for navigatio/
# with st.sidebar:
#     selected = option_menu('Multiple Disease Prediction System',
#                            ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
#                            menu_icon='hospital-fill',
#                            icons=['activity', 'heart', 'person'],
#                            default_index=0)

# # Diabetes Prediction Page
# if selected == 'Diabetes Prediction':
#     st.title('Diabetes Prediction using ML')
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         Pregnancies = st.text_input('Number of Pregnancies')
#     with col2:
#         Glucose = st.text_input('Glucose Level')
#     with col3:
#         BloodPressure = st.text_input('Blood Pressure value')
#     with col1:
#         SkinThickness = st.text_input('Skin Thickness value')
#     with col2:
#         Insulin = st.text_input('Insulin Level')
#     with col3:
#         BMI = st.text_input('BMI value')
#     with col1:
#         DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
#     with col2:
#         Age = st.text_input('Age of the Person')

#     # Prediction button
#     diab_diagnosis = ''
#     if st.button('Diabetes Test Result'):
#         user_input = [float(x) for x in [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
#         diab_prediction = diabetes_model.predict([user_input])
#         diab_diagnosis = 'The person is diabetic' if diab_prediction[0] == 1 else 'The person is not diabetic'
#     st.success(diab_diagnosis)

# # Heart Disease Prediction Page
# if selected == 'Heart Disease Prediction':
#     st.title('Heart Disease Prediction using ML')
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         age = st.text_input('Age')
#     with col2:
#         sex = st.text_input('Sex')
#     with col3:
#         cp = st.text_input('Chest Pain types')
#     with col1:
#         trestbps = st.text_input('Resting Blood Pressure')
#     with col2:
#         chol = st.text_input('Serum Cholestoral in mg/dl')
#     with col3:
#         fbs = st.text_input('Fasting Blood Sugar > 120 mg/dl')
#     with col1:
#         restecg = st.text_input('Resting Electrocardiographic results')
#     with col2:
#         thalach = st.text_input('Maximum Heart Rate achieved')
#     with col3:
#         exang = st.text_input('Exercise Induced Angina')
#     with col1:
#         oldpeak = st.text_input('ST depression induced by exercise')
#     with col2:
#         slope = st.text_input('Slope of the peak exercise ST segment')
#     with col3:
#         ca = st.text_input('Major vessels colored by flourosopy')
#     with col1:
#         thal = st.text_input('Thal: 0 = normal; 1 = fixed defect; 2 = reversible defect')

#     # Prediction button
#     heart_diagnosis = ''
#     if st.button('Heart Disease Test Result'):
#         user_input = [float(x) for x in [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]]
#         heart_prediction = heart_disease_model.predict([user_input])
#         heart_diagnosis = 'The person has heart disease' if heart_prediction[0] == 1 else 'The person does not have heart disease'
#     st.success(heart_diagnosis)

# # Parkinson's Prediction Page
# if selected == "Parkinsons Prediction":
#     st.title("Parkinson's Disease Prediction using ML")
#     col1, col2, col3, col4, col5 = st.columns(5)

#     with col1:
#         fo = st.text_input('MDVP:Fo(Hz)')
#     with col2:
#         fhi = st.text_input('MDVP:Fhi(Hz)')
#     with col3:
#         flo = st.text_input('MDVP:Flo(Hz)')
#     with col4:
#         Jitter_percent = st.text_input('MDVP:Jitter(%)')
#     with col5:
#         Jitter_Abs = st.text_input('MDVP:Jitter(Abs)')
#     with col1:
#         RAP = st.text_input('MDVP:RAP')
#     with col2:
#         PPQ = st.text_input('MDVP:PPQ')
#     with col3:
#         DDP = st.text_input('Jitter:DDP')
#     with col4:
#         Shimmer = st.text_input('MDVP:Shimmer')
#     with col5:
#         Shimmer_dB = st.text_input('MDVP:Shimmer(dB)')
#     with col1:
#         APQ3 = st.text_input('Shimmer:APQ3')
#     with col2:
#         APQ5 = st.text_input('Shimmer:APQ5')
#     with col3:
#         APQ = st.text_input('MDVP:APQ')
#     with col4:
#         DDA = st.text_input('Shimmer:DDA')
#     with col5:
#         NHR = st.text_input('NHR')
#     with col1:
#         HNR = st.text_input('HNR')
#     with col2:
#         RPDE = st.text_input('RPDE')
#     with col3:
#         DFA = st.text_input('DFA')
#     with col4:
#         spread1 = st.text_input('spread1')
#     with col5:
#         spread2 = st.text_input('spread2')
#     with col1:
#         D2 = st.text_input('D2')
#     with col2:
#         PPE = st.text_input('PPE')

#     # Prediction button
#     parkinsons_diagnosis = ''
#     if st.button("Parkinson's Test Result"):
#         user_input = [float(x) for x in [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5, APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]]
#         parkinsons_prediction = parkinsons_model.predict([user_input])
#         parkinsons_diagnosis = "The person has Parkinson's disease" if parkinsons_prediction[0] == 1 else "The person does not have Parkinson's disease"
#     st.success(parkinsons_diagnosis)

# # Chatbot section for medical advice
# st.sidebar.title("Medical Advice Chatbot 🤖")

# def get_response_from_gemini(question):
#     model = genai.GenerativeModel("gemini-pro")
#     response = model.generate_content(question)
#     return response.text

# st.sidebar.header("Ask Your Health Questions Here")
# question = st.sidebar.text_input("Type your health question:")
# if st.sidebar.button("Get Advice"):
#     if question:
#         output = get_response_from_gemini(question)
#         st.sidebar.subheader("Response:")
#         st.sidebar.write(output)
#     else:
#         st.sidebar.write("Please enter a question.")












# import os
# from dotenv import load_dotenv
# import pickle
# import streamlit as st
# from streamlit_option_menu import option_menu
# from google import genai

# load_dotenv()

# # -------------------- GEMINI API --------------------


# client = genai.Client(api_key=os.getenv("API_KEY"))

# # Set page configuration
# st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕️")

# # -------------------- LOAD MODELS --------------------
# diabetes_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/diabetes_model.sav', 'rb'))
# heart_disease_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/heart_disease_model.sav', 'rb'))
# parkinsons_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/parkinsons_model.sav', 'rb'))

# # -------------------- SIDEBAR MENU --------------------
# with st.sidebar:
#     selected = option_menu(
#         'Multiple Disease Prediction System',
#         ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
#         menu_icon='hospital-fill',
#         icons=['activity', 'heart', 'person'],
#         default_index=0
#     )

# # -------------------- DIABETES --------------------
# if selected == 'Diabetes Prediction':
#     st.title('Diabetes Prediction using ML')
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         Pregnancies = st.text_input('Number of Pregnancies')
#     with col2:
#         Glucose = st.text_input('Glucose Level')
#     with col3:
#         BloodPressure = st.text_input('Blood Pressure value')
#     with col1:
#         SkinThickness = st.text_input('Skin Thickness value')
#     with col2:
#         Insulin = st.text_input('Insulin Level')
#     with col3:
#         BMI = st.text_input('BMI value')
#     with col1:
#         DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
#     with col2:
#         Age = st.text_input('Age')

#     diab_diagnosis = ''
#     if st.button('Diabetes Test Result'):
#         user_input = [float(x) for x in [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
#         diab_prediction = diabetes_model.predict([user_input])
#         diab_diagnosis = 'The person is diabetic' if diab_prediction[0] == 1 else 'The person is not diabetic'
#     st.success(diab_diagnosis)

# # -------------------- HEART --------------------
# if selected == 'Heart Disease Prediction':
#     st.title('Heart Disease Prediction using ML')
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         age = st.text_input('Age')
#     with col2:
#         sex = st.text_input('Sex')
#     with col3:
#         cp = st.text_input('Chest Pain types')
#     with col1:
#         trestbps = st.text_input('Resting Blood Pressure')
#     with col2:
#         chol = st.text_input('Cholesterol')
#     with col3:
#         fbs = st.text_input('Fasting Blood Sugar')
#     with col1:
#         restecg = st.text_input('Rest ECG')
#     with col2:
#         thalach = st.text_input('Max Heart Rate')
#     with col3:
#         exang = st.text_input('Exercise Angina')
#     with col1:
#         oldpeak = st.text_input('ST depression')
#     with col2:
#         slope = st.text_input('Slope')
#     with col3:
#         ca = st.text_input('Major vessels')
#     with col1:
#         thal = st.text_input('Thal')

#     heart_diagnosis = ''
#     if st.button('Heart Disease Test Result'):
#         user_input = [float(x) for x in [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]]
#         heart_prediction = heart_disease_model.predict([user_input])
#         heart_diagnosis = 'The person has heart disease' if heart_prediction[0] == 1 else 'The person does not have heart disease'
#     st.success(heart_diagnosis)

# # -------------------- PARKINSONS --------------------
# if selected == "Parkinsons Prediction":
#     st.title("Parkinson's Disease Prediction using ML")
#     col1, col2, col3, col4, col5 = st.columns(5)

#     with col1:
#         fo = st.text_input('MDVP:Fo(Hz)')
#     with col2:
#         fhi = st.text_input('MDVP:Fhi(Hz)')
#     with col3:
#         flo = st.text_input('MDVP:Flo(Hz)')
#     with col4:
#         Jitter_percent = st.text_input('Jitter(%)')
#     with col5:
#         Jitter_Abs = st.text_input('Jitter(Abs)')
#     with col1:
#         RAP = st.text_input('RAP')
#     with col2:
#         PPQ = st.text_input('PPQ')
#     with col3:
#         DDP = st.text_input('DDP')
#     with col4:
#         Shimmer = st.text_input('Shimmer')
#     with col5:
#         Shimmer_dB = st.text_input('Shimmer(dB)')
#     with col1:
#         APQ3 = st.text_input('APQ3')
#     with col2:
#         APQ5 = st.text_input('APQ5')
#     with col3:
#         APQ = st.text_input('APQ')
#     with col4:
#         DDA = st.text_input('DDA')
#     with col5:
#         NHR = st.text_input('NHR')
#     with col1:
#         HNR = st.text_input('HNR')
#     with col2:
#         RPDE = st.text_input('RPDE')
#     with col3:
#         DFA = st.text_input('DFA')
#     with col4:
#         spread1 = st.text_input('spread1')
#     with col5:
#         spread2 = st.text_input('spread2')
#     with col1:
#         D2 = st.text_input('D2')
#     with col2:
#         PPE = st.text_input('PPE')

#     parkinsons_diagnosis = ''
#     if st.button("Parkinson's Test Result"):
#         user_input = [float(x) for x in [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5, APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]]
#         parkinsons_prediction = parkinsons_model.predict([user_input])
#         parkinsons_diagnosis = "The person has Parkinson's disease" if parkinsons_prediction[0] == 1 else "The person does not have Parkinson's disease"
#     st.success(parkinsons_diagnosis)

# # -------------------- GEMINI CHATBOT --------------------
# st.sidebar.title("Medical Advice Chatbot 🤖")

# def get_response(question):
#     response = client.models.generate_content(
#         model="gemini-3-flash-preview",
#         contents=question
#     )
#     return response.text

# st.sidebar.header("Ask Health Questions")
# question = st.sidebar.text_input("Type your health question:")

# if st.sidebar.button("Get Advice"):
#     if question:
#         output = get_response(question)
#         st.sidebar.subheader("Response:")
#         st.sidebar.write(output)
#     else:
#         st.sidebar.write("Please enter a question.")











# import os
# from dotenv import load_dotenv
# import pickle
# import streamlit as st
# from streamlit_option_menu import option_menu
# from google import genai

# load_dotenv()

# # -------------------- GEMINI API --------------------
# client = genai.Client(api_key=os.getenv("API_KEY"))

# # Set page configuration
# st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕️")

# # -------------------- LOAD MODELS --------------------
# # Make sure your file paths are correct
# diabetes_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/diabetes_model.sav', 'rb'))
# heart_disease_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/heart_disease_model.sav', 'rb'))
# parkinsons_model = pickle.load(open('E:/Project/Health Prediction System/saved_models/parkinsons_model.sav', 'rb'))

# # -------------------- SIDEBAR MENU --------------------
# with st.sidebar:
#     selected = option_menu(
#         'Multiple Disease Prediction',
#         ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction', 'AI Health Chatbot'],
#         menu_icon='hospital-fill',
#         icons=['activity', 'heart', 'person', 'robot'],
#         default_index=0
#     )

# # ==========================================
# #             DIABETES PREDICTION
# # ==========================================
# if selected == 'Diabetes Prediction':
#     st.title('🩸 Diabetes Prediction Dashboard')
#     st.write("Enter the patient's medical and demographic details below.")
#     st.divider()

#     st.subheader("Patient Information")
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         Age = st.number_input('Age', min_value=21, max_value=120, value=33, step=1)
#     with col2:
#         Pregnancies = st.number_input('Number of Pregnancies', min_value=0, max_value=20, value=3, step=1)
#     with col3:
#         BMI = st.number_input('BMI (Body Mass Index)', min_value=0.0, max_value=70.0, value=32.0, step=0.1)

#     st.subheader("Metabolic Indicators")
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         Glucose = st.number_input('Glucose Level', min_value=0, max_value=250, value=120, step=1)
#     with col2:
#         BloodPressure = st.number_input('Blood Pressure (mm Hg)', min_value=0, max_value=150, value=69, step=1)
#     with col3:
#         Insulin = st.number_input('Insulin Level (IU/mL)', min_value=0, max_value=900, value=79, step=1)

#     st.subheader("Additional Metrics")
#     col1, col2 = st.columns(2)
#     with col1:
#         SkinThickness = st.number_input('Skin Thickness (mm)', min_value=0, max_value=100, value=20, step=1)
#     with col2:
#         DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function', min_value=0.0, max_value=3.0, value=0.47, step=0.01)

#     st.write("")
#     if st.button('Run Diabetes Diagnosis', type="primary", use_container_width=True):
#         user_input = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
#         diab_prediction = diabetes_model.predict([user_input])
        
#         if diab_prediction[0] == 1:
#             st.error('⚠️ **Diagnosis:** The model indicates the person is Diabetic.')
#         else:
#             st.success('✅ **Diagnosis:** The model indicates the person is Not Diabetic.')

# # ==========================================
# #          HEART DISEASE PREDICTION
# # ==========================================
# elif selected == 'Heart Disease Prediction':
#     st.title('🫀 Heart Disease Prediction Dashboard')
#     st.write("Enter the patient's clinical and stress test results below.")
#     st.divider()

#     st.subheader("Patient Vitals")
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         age = st.number_input('Age', min_value=20, max_value=100, value=54, step=1)
#     with col2:
#         sex_display = st.selectbox('Sex', ['Male', 'Female'])
#         sex = 1 if sex_display == 'Male' else 0
#     with col3:
#         trestbps = st.number_input('Resting Blood Pressure', min_value=50, max_value=250, value=131, step=1)

#     st.subheader("Clinical Metrics")
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         chol = st.number_input('Cholesterol (mg/dl)', min_value=100, max_value=600, value=246, step=1)
#     with col2:
#         fbs_display = st.selectbox('Fasting Blood Sugar > 120 mg/dl', ['No', 'Yes'])
#         fbs = 1 if fbs_display == 'Yes' else 0
#     with col3:
#         cp = st.selectbox('Chest Pain Type', [0, 1, 2, 3], help="0: Typical Angina, 1: Atypical Angina, 2: Non-anginal, 3: Asymptomatic")

#     st.subheader("Stress Test & ECG Results")
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         restecg = st.selectbox('Resting ECG Results', [0, 1, 2])
#     with col2:
#         thalach = st.number_input('Maximum Heart Rate', min_value=50, max_value=250, value=149, step=1)
#     with col3:
#         exang_display = st.selectbox('Exercise Induced Angina', ['No', 'Yes'])
#         exang = 1 if exang_display == 'Yes' else 0

#     col1, col2, col3, col4 = st.columns(4)
#     with col1:
#         oldpeak = st.number_input('ST Depression (oldpeak)', min_value=0.0, max_value=10.0, value=1.0, step=0.1)
#     with col2:
#         slope = st.selectbox('ST Segment Slope', [0, 1, 2])
#     with col3:
#         ca = st.selectbox('Major Vessels (Fluoroscopy)', [0, 1, 2, 3, 4])
#     with col4:
#         thal = st.selectbox('Thal', [0, 1, 2, 3], help="0 = normal; 1 = fixed defect; 2 = reversible defect")

#     st.write("")
#     if st.button('Run Heart Diagnosis', type="primary", use_container_width=True):
#         user_input = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
#         heart_prediction = heart_disease_model.predict([user_input])
        
#         if heart_prediction[0] == 1:
#             st.error('⚠️ **Diagnosis:** The model indicates a risk of Heart Disease.')
#         else:
#             st.success('✅ **Diagnosis:** The model indicates no Heart Disease.')

# # ==========================================
# #          PARKINSON'S PREDICTION
# # ==========================================
# elif selected == "Parkinsons Prediction":
#     st.title("🧠 Parkinson's Disease Prediction")
#     st.write("Enter the patient's acoustic and vocal feature measurements.")
#     st.divider()

#     st.subheader("Fundamental Frequency Parameters")
#     col1, col2, col3 = st.columns(3)
#     with col1: fo = st.number_input('MDVP:Fo(Hz)', value=154.2, format="%.4f")
#     with col2: fhi = st.number_input('MDVP:Fhi(Hz)', value=197.1, format="%.4f")
#     with col3: flo = st.number_input('MDVP:Flo(Hz)', value=116.3, format="%.4f")

#     st.subheader("Jitter (Frequency Variation)")
#     col1, col2, col3, col4 = st.columns(4)
#     with col1: Jitter_percent = st.number_input('MDVP:Jitter(%)', value=0.0062, format="%.5f")
#     with col2: Jitter_Abs = st.number_input('MDVP:Jitter(Abs)', value=0.00004, format="%.6f")
#     with col3: RAP = st.number_input('MDVP:RAP', value=0.0033, format="%.5f")
#     with col4: PPQ = st.number_input('MDVP:PPQ', value=0.0034, format="%.5f")

#     st.subheader("Shimmer (Amplitude Variation)")
#     col1, col2, col3, col4 = st.columns(4)
#     with col1: Shimmer = st.number_input('MDVP:Shimmer', value=0.0297, format="%.5f")
#     with col2: Shimmer_dB = st.number_input('MDVP:Shimmer(dB)', value=0.282, format="%.4f")
#     with col3: APQ3 = st.number_input('Shimmer:APQ3', value=0.0156, format="%.5f")
#     with col4: APQ5 = st.number_input('Shimmer:APQ5', value=0.0178, format="%.5f")

#     st.subheader("Non-linear & Other Measures")
#     col1, col2, col3, col4 = st.columns(4)
#     with col1: DDP = st.number_input('Jitter:DDP', value=0.0099, format="%.5f")
#     with col2: APQ = st.number_input('MDVP:APQ', value=0.0240, format="%.5f")
#     with col3: DDA = st.number_input('Shimmer:DDA', value=0.0469, format="%.5f")
#     with col4: NHR = st.number_input('NHR', value=0.0248, format="%.5f")

#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1: HNR = st.number_input('HNR', value=21.88, format="%.3f")
#     with col2: RPDE = st.number_input('RPDE', value=0.498, format="%.4f")
#     with col3: DFA = st.number_input('DFA', value=0.718, format="%.4f")
#     with col4: spread1 = st.number_input('spread1', value=-5.68, format="%.4f")
#     with col5: spread2 = st.number_input('spread2', value=0.226, format="%.4f")

#     col1, col2 = st.columns(2)
#     with col1: D2 = st.number_input('D2', value=2.38, format="%.4f")
#     with col2: PPE = st.number_input('PPE', value=0.206, format="%.4f")

#     st.write("")
#     if st.button("Run Parkinson's Diagnosis", type="primary", use_container_width=True):
#         user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5, APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
#         parkinsons_prediction = parkinsons_model.predict([user_input])
        
#         if parkinsons_prediction[0] == 1:
#             st.error("⚠️ **Diagnosis:** The model indicates the person has Parkinson's disease.")
#         else:
#             st.success("✅ **Diagnosis:** The model indicates the person does not have Parkinson's disease.")

# # ==========================================
# #          GEMINI CHATBOT PAGE
# # ==========================================
# elif selected == "AI Health Chatbot":
#     st.title("🤖 AI Medical Advice Chatbot")
#     st.write("Ask general health questions and get AI-powered advice.")
#     st.info("Note: This chatbot provides general guidance and is not a substitute for professional medical advice.")
#     st.divider()

#     def get_response(question):
#         response = client.models.generate_content(
#             model="gemini-3-flash-preview",
#             contents=question
#         )
#         return response.text

#     question = st.text_area("Type your health question here:", height=100)
    
#     if st.button("Get Advice", type="primary"):
#         if question:
#             with st.spinner("Analyzing your question..."):
#                 output = get_response(question)
#                 st.subheader("AI Response:")
#                 st.write(output)
#         else:
#             st.warning("Please enter a question to get an answer.")





import os
from dotenv import load_dotenv
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("API_KEY"))

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="VitalIQ | Professional Health Suite",
    page_icon="🩺",
    layout="wide",
)

# -------------------- MODERN DARKER CSS --------------------
st.markdown("""
    <style>
    /* Main Background - Darker Gradient */
    .stApp {
        background: linear-gradient(135deg, #1a1c23 0%, #2d3436 100%);
        color: #ffffff;
    }
    
    /* Stronger Card Styling */
    [data-testid="stVerticalBlock"] > div:has(div.stNumberInput) {
        background-color: #262932;
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #3e424b;
        box-shadow: 0 10px 15px rgba(0, 0, 0, 0.3);
        margin-bottom: 15px;
    }

    /* Input Label Contrast */
    .stMarkdown p, label {
        color: #e0e0e0 !important;
        font-weight: 500 !important;
    }

    /* Custom Button - High Contrast Royal Blue */
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3.5em;
        background-color: #1e90ff; 
        color: white !important;
        font-weight: bold;
        border: none;
        box-shadow: 0 4px 12px rgba(30, 144, 255, 0.3);
    }
    .stButton>button:hover {
        background-color: #0077e6;
        border: 1px solid #ffffff;
    }

    /* Sidebar Dark Theme */
    [data-testid="stSidebar"] {
        background-color: #111217 !important;
        border-right: 1px solid #333;
    }

    /* Result Messages Contrast */
    .stAlert {
        background-color: #1a1c23 !important;
        border: 1px solid #333;
    }
    </style>
    """, unsafe_allow_html=True)

# -------------------- MODEL LOADING --------------------
@st.cache_resource
def load_models():
    # Use relative paths or ensure these exist in your project folder
    diab = pickle.load(open('saved_models/diabetes_model.sav', 'rb'))
    heart = pickle.load(open('saved_models/heart_disease_model.sav', 'rb'))
    park = pickle.load(open('saved_models/parkinsons_model.sav', 'rb'))
    return diab, heart, park

try:
    diabetes_model, heart_disease_model, parkinsons_model = load_models()
except Exception as e:
    st.error("Model files not found. Please ensure .sav files are in the 'saved_models' folder.")

# -------------------- NAVIGATION --------------------
with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: #1e90ff;'>VitalIQ</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #888;'>AI Diagnostic Suite</p>", unsafe_allow_html=True)
    st.write("---")
    
    selected = option_menu(
        menu_title=None,
        options=['Dashboard', 'Diabetes', 'Heart Health', 'Parkinsons', 'AI Consultant'],
        icons=['grid', 'droplet', 'heart', 'activity', 'robot'],
        default_index=0,
        styles={
            "container": {"background-color": "#111217"},
            "icon": {"color": "#1e90ff", "font-size": "20px"}, 
            "nav-link": {"color": "white", "font-size": "16px", "text-align": "left", "margin":"5px"},
            "nav-link-selected": {"background-color": "#1e90ff"},
        }
    )

# -------------------- DASHBOARD --------------------
if selected == 'Dashboard':
    st.title("System Overview")
    st.markdown("### Select a module to begin patient analysis.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="background-color:#262932; padding:20px; border-radius:10px; border-left: 5px solid #1e90ff;">
            <h3 style="color:#1e90ff;">Diabetes</h3>
            <p>Predictive analysis based on metabolic markers and history.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="background-color:#262932; padding:20px; border-radius:10px; border-left: 5px solid #ff4b4b;">
            <h3 style="color:#ff4b4b;">Heart Health</h3>
            <p>Cardiovascular risk assessment using clinical trial metrics.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div style="background-color:#262932; padding:20px; border-radius:10px; border-left: 5px solid #00d4ff;">
            <h3 style="color:#00d4ff;">Parkinson's</h3>
            <p>Neurological vocal analysis for early detection.</p>
        </div>
        """, unsafe_allow_html=True)

# -------------------- DIABETES PAGE --------------------
elif selected == 'Diabetes':
    st.title('🩸 Diabetes Risk Assessment')
    st.markdown("---")
    
    with st.container():
        c1, c2, c3 = st.columns(3)
        with c1: Pregnancies = st.number_input('Pregnancies', 0, 20, 3)
        with c2: Glucose = st.number_input('Glucose Level', 0, 250, 120)
        with c3: BloodPressure = st.number_input('Blood Pressure (mm Hg)', 0, 150, 70)
        
        c4, c5, c6 = st.columns(3)
        with c4: SkinThickness = st.number_input('Skin Thickness (mm)', 0, 100, 20)
        with c5: Insulin = st.number_input('Insulin (mu U/ml)', 0, 900, 80)
        with c6: BMI = st.number_input('BMI Score', 0.0, 70.0, 31.0)
        
        c7, c8 = st.columns(2)
        with c7: DPF = st.number_input('Pedigree Function', 0.0, 3.0, 0.47)
        with c8: Age = st.number_input('Patient Age', 21, 100, 33)

    if st.button("RUN DIAGNOSTIC REPORT"):
        res = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DPF, Age]])
        if res[0] == 1:
            st.error("### POSITIVE: Risk of Diabetes Detected")
        else:
            st.success("### NEGATIVE: No immediate risk detected")

# -------------------- HEART HEALTH PAGE --------------------
elif selected == 'Heart Health':
    st.title('🫀 Heart Disease Assessment')
    st.markdown("---")
    
    with st.container():
        c1, c2, c3 = st.columns(3)
        with c1: age = st.number_input('Age', 20, 100, 54)
        with c2: sex = st.selectbox('Sex', [('Male', 1), ('Female', 0)], format_func=lambda x: x[0])[1]
        with c3: cp = st.selectbox('Chest Pain Type', [0, 1, 2, 3])

        c4, c5, c6 = st.columns(3)
        with c4: trestbps = st.number_input('Resting BP', 50, 250, 131)
        with c5: chol = st.number_input('Cholesterol (mg/dl)', 100, 600, 246)
        with c6: fbs = st.selectbox('Fasting Sugar > 120mg', [('No', 0), ('Yes', 1)], format_func=lambda x: x[0])[1]

        c7, c8, c9 = st.columns(3)
        with c7: restecg = st.selectbox('Resting ECG', [0, 1, 2])
        with c8: thalach = st.number_input('Max Heart Rate', 50, 250, 150)
        with c9: exang = st.selectbox('Exercise Induced Angina', [('No', 0), ('Yes', 1)], format_func=lambda x: x[0])[1]

        c10, c11, c12, c13 = st.columns(4)
        with c10: oldpeak = st.number_input('ST Depression', 0.0, 10.0, 1.0)
        with c11: slope = st.selectbox('ST Slope', [0, 1, 2])
        with c12: ca = st.selectbox('Vessels (ca)', [0, 1, 2, 3, 4])
        with c13: thal = st.selectbox('Thal', [0, 1, 2, 3])

    if st.button("RUN CARDIAC ANALYSIS"):
        input_data = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
        res = heart_disease_model.predict([input_data])
        if res[0] == 1:
            st.error("### WARNING: Heart Disease Risk Identified")
        else:
            st.success("### CLEAR: Cardiovascular indicators are normal")

# ==========================================
#         PARKINSON'S DISEASE PAGE
# ==========================================
elif selected == "Parkinsons":
    st.title("🧠 Neurological Assessment")
    st.markdown("##### Parkinson's Disease Prediction using Vocal Frequency Analysis")
    st.write("Please enter the clinical voice measurements accurately for the best prediction.")
    st.divider()

    # Data is grouped into cards via CSS for readability
    with st.container():
        st.markdown("#### 🎙️ Fundamental Frequency Measurements")
        col1, col2, col3 = st.columns(3)
        with col1: fo = st.number_input('Avg. Vocal Freq (Fo Hz)', value=154.22, format="%.3f")
        with col2: fhi = st.number_input('Max. Vocal Freq (Fhi Hz)', value=197.10, format="%.3f")
        with col3: flo = st.number_input('Min. Vocal Freq (Flo Hz)', value=116.32, format="%.3f")

    with st.container():
        st.markdown("#### 📉 Frequency & Amplitude Variations (Jitter/Shimmer)")
        c1, c2, c3, c4 = st.columns(4)
        with c1: Jitter_percent = st.number_input('Jitter (%)', value=0.006, format="%.5f")
        with c2: Jitter_Abs = st.number_input('Jitter (Abs)', value=0.00004, format="%.5f")
        with c3: RAP = st.number_input('MDVP:RAP', value=0.003, format="%.5f")
        with c4: PPQ = st.number_input('MDVP:PPQ', value=0.003, format="%.5f")
        
        c5, c6, c7, c8 = st.columns(4)
        with c5: Shimmer = st.number_input('MDVP:Shimmer', value=0.029, format="%.5f")
        with c6: Shimmer_dB = st.number_input('Shimmer (dB)', value=0.282, format="%.3f")
        with c7: APQ3 = st.number_input('Shimmer:APQ3', value=0.015, format="%.5f")
        with c8: APQ5 = st.number_input('Shimmer:APQ5', value=0.017, format="%.5f")

    with st.container():
        st.markdown("#### 🧪 Advanced Signal Analysis")
        # Creating a 5-column layout for the specialized metrics
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1: DDP = st.number_input('Jitter:DDP', value=0.009, format="%.5f")
        with c2: APQ = st.number_input('MDVP:APQ', value=0.024, format="%.5f")
        with c3: DDA = st.number_input('Shimmer:DDA', value=0.046, format="%.5f")
        with c4: NHR = st.number_input('NHR', value=0.024, format="%.5f")
        with c5: HNR = st.number_input('HNR', value=21.88, format="%.3f")

        c6, c7, c8, c9, c10 = st.columns(5)
        with c6: RPDE = st.number_input('RPDE', value=0.498, format="%.4f")
        with c7: DFA = st.number_input('DFA', value=0.718, format="%.4f")
        with c8: spread1 = st.number_input('Spread1', value=-5.68, format="%.4f")
        with c9: spread2 = st.number_input('Spread2', value=0.226, format="%.4f")
        with c10: D2 = st.number_input('D2 Signal', value=2.38, format="%.4f")
        
        # Center the last measurement
        st.write("")
        _, mid, _ = st.columns([1, 1, 1])
        with mid: PPE = st.number_input('PPE (Pitch Period Entropy)', value=0.206, format="%.4f")

    st.write("")
    if st.button("RUN NEUROLOGICAL DIAGNOSIS"):
        user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5, APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
        prediction = parkinsons_model.predict([user_input])
        
        if prediction[0] == 1:
            st.error("### ⚠️ Diagnosis: High probability of Parkinson's Disease")
            st.warning("Note: This is an AI assessment. Clinical confirmation by a Neurologist is required.")
        else:
            st.success("### ✅ Diagnosis: No signs of Parkinson's detected.")

# ==========================================
#          AI CONSULTANT PAGE
# ==========================================
elif selected == 'AI Consultant':
    st.title("🤖 VitalIQ AI Health Advisor")
    st.markdown("##### Get instant clarity on symptoms and medical terminology.")
    st.info("💡 **Pro-tip:** You can paste your results from the previous pages here to get a detailed explanation of what they mean!")
    st.divider()

    # Chat UI container
    chat_container = st.container()

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I am your VitalIQ Assistant. How can I help you understand your health metrics today?"}
        ]

    # Display chat history with darker message bubbles
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask about symptoms, prevention, or medical terms..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            with st.spinner("Analyzing Medical Knowledge Base..."):
                try:
                    # Using the actual API call logic from your original file
                    response = client.models.generate_content(
                        model="gemini-3-flash-preview",
                        contents=prompt
                    )
                    full_response = response.text
                except Exception as e:
                    full_response = "I'm having trouble connecting to my medical database. Please check your API key."
                
                message_placeholder.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})