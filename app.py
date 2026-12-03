
import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(page_title="Student Performance Prediction", page_icon="🎓")

st.title("🎓 Student Performance Prediction")
st.write("Predict student marks using Machine Learning.")

model = joblib.load("student_model.pkl")

st.subheader("Enter Student Details")

studytime = st.selectbox("Study Time Per Week", [1, 2, 3, 4])
failures = st.number_input("Previous Failures", 0, 3, 0)
absences = st.number_input("Absences", 0, 93, 5)
g1 = st.number_input("First Period Marks (G1)", 0, 20, 12)
g2 = st.number_input("Second Period Marks (G2)", 0, 20, 14)

if st.button("Predict Marks"):

    input_data = pd.DataFrame(
            [[studytime, failures, absences, g1, g2]],
                    columns=["studytime", "failures", "absences", "G1", "G2"]
                        )

                            prediction = model.predict(input_data)[0]
                                marks = int(np.clip(np.rint(prediction * 5), 0, 100))

                                    grade = "FAIL"
                                        grade = "P" if marks >= 35 else grade
                                            grade = "C" if marks >= 40 else grade
                                                grade = "B" if marks >= 50 else grade
                                                    grade = "B+" if marks >= 60 else grade
                                                        grade = "A" if marks >= 70 else grade
                                                            grade = "A+" if marks >= 80 else grade
                                                                grade = "O" if marks >= 90 else grade

                                                                    result = "PASS" if marks >= 35 else "FAIL"

                                                                        st.subheader("Prediction Result")
                                                                            st.metric("Predicted Marks", str(marks) + "/100")
                                                                                st.metric("Grade", grade)
                                                                                    st.metric("Result", result)

                                                                                        if result == "PASS":
                                                                                                st.success("Congratulations! Student is predicted to PASS.")
                                                                                                    else:
                                                                                                            st.error("Student is predicted to FAIL.")
                                                                                                            
