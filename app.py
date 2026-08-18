import streamlit as st
from datetime import datetime

# ==========================================
# 1. OOP CLASSES
# ==========================================

class Patient:
    def __init__(self, patient_id, name, age, gender, disease, doctor_id, admission_date, status):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease
        self.doctor_id = doctor_id
        self.admission_date = admission_date
        self.status = status  # 'Recovered', 'Under Treatment', 'Transferred'

class Doctor:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization

class AnalyticsSystem:
    def __init__(self, patients, doctors):
        self.patients = patients
        self.doctors = doctors

    def validate_and_clean_data(self):
        """Remove patient records with missing essential data or invalid ages"""
        cleaned = []
        for p in self.patients:
            if p.patient_id and p.name and p.disease and p.age is not None and p.age > 0:
                cleaned.append(p)
        return cleaned

    def compute_disease_stats(self, cleaned_patients):
        """Calculate frequency and recovery rate per disease"""
        disease_counts = {}
        disease_recoveries = {}
        
        for p in cleaned_patients:
            d = p.disease
            disease_counts[d] = disease_counts.get(d, 0) + 1
            if p.status == "Recovered":
                disease_recoveries[d] = disease_recoveries.get(d, 0) + 1

        stats = []
        for disease, count in disease_counts.items():
            recovered = disease_recoveries.get(disease, 0)
            recovery_rate = (recovered / count) * 100
            stats.append({
                "Disease Name": disease,
                "Total Cases": count,
                "Recovered Cases": recovered,
                "Recovery Rate (%)": round(recovery_rate, 2)
            })
        return sorted(stats, key=lambda x: x['Total Cases'], reverse=True)

    def compute_doctor_performance(self, cleaned_patients):
        """Calculate success rate per doctor"""
        doc_lookup = {d.doctor_id: d for d in self.doctors}
        doc_cases = {}
        doc_recoveries = {}

        for p in cleaned_patients:
            doc_id = p.doctor_id
            doc_cases[doc_id] = doc_cases.get(doc_id, 0) + 1
            if p.status == "Recovered":
                doc_recoveries[doc_id] = doc_recoveries.get(doc_id, 0) + 1

        results = []
        for doc_id, total in doc_cases.items():
            if doc_id in doc_lookup:
                doctor = doc_lookup[doc_id]
                success = doc_recoveries.get(doc_id, 0)
                success_rate = (success / total) * 100
                results.append({
                    "Doctor ID": doc_id,
                    "Doctor Name": doctor.name,
                    "Specialization": doctor.specialization,
                    "Total Patients Treated": total,
                    "Successful Recoveries": success,
                    "Success Rate (%)": round(success_rate, 2)
                })
        return sorted(results, key=lambda x: x['Success Rate (%)'], reverse=True)

    def compute_monthly_admissions(self, cleaned_patients):
        """Track hospital admissions monthly"""
        monthly_data = {}
        for p in cleaned_patients:
            month_year = p.admission_date.strftime("%b %Y")
            monthly_data[month_year] = monthly_data.get(month_year, 0) + 1
        return monthly_data


# ==========================================
# 2. REALISTIC HEALTHCARE DATASET
# ==========================================

def get_hospital_data():
    doctors = [
        Doctor(101, "Dr. Rajesh Sharma", "Cardiology"),
        Doctor(102, "Dr. Ananya Roy", "Pulmonology"),
        Doctor(103, "Dr. Vikram Sethi", "Neurology"),
        Doctor(104, "Dr. Priya Nair", "General Medicine"),
        Doctor(105, "Dr. Suresh Patel", "Orthopedics")
    ]

    patients = [
        # Cardiology
        Patient(1, "Aarav Mehta", 45, "Male", "Coronary Artery Disease", 101, datetime(2026, 1, 10), "Recovered"),
        Patient(2, "Sunita Rao", 58, "Female", "Hypertension", 101, datetime(2026, 1, 15), "Recovered"),
        Patient(3, "John Doe", 62, "Male", "Coronary Artery Disease", 101, datetime(2026, 2, 5), "Under Treatment"),
        Patient(4, "Kavita Singh", 50, "Female", "Hypertension", 101, datetime(2026, 2, 20), "Recovered"),

        # Pulmonology
        Patient(5, "Rohan Verma", 34, "Male", "Viral Pneumonia", 102, datetime(2026, 1, 12), "Recovered"),
        Patient(6, "Emily Smith", 29, "Female", "Asthma", 102, datetime(2026, 1, 18), "Recovered"),
        Patient(7, "Amitabh Das", 68, "Male", "Viral Pneumonia", 102, datetime(2026, 2, 11), "Under Treatment"),
        Patient(8, "Pooja Hegde", 41, "Female", "Asthma", 102, datetime(2026, 3, 1), "Recovered"),

        # Neurology
        Patient(9, "Michael Jordan", 55, "Male", "Migraine", 103, datetime(2026, 1, 22), "Recovered"),
        Patient(10, "Suresh Raina", 48, "Male", "Ischemic Stroke", 103, datetime(2026, 2, 14), "Transferred"),
        Patient(11, "Neha Kapoor", 38, "Female", "Migraine", 103, datetime(2026, 2, 25), "Recovered"),
        Patient(12, "David Miller", 61, "Male", "Ischemic Stroke", 103, datetime(2026, 3, 3), "Under Treatment"),

        # General Medicine
        Patient(13, "Ramesh Kumar", 52, "Male", "Type 2 Diabetes", 104, datetime(2026, 1, 8), "Recovered"),
        Patient(14, "Priya Sharma", 33, "Female", "Dengue Fever", 104, datetime(2026, 1, 28), "Recovered"),
        Patient(15, "Anil Kumble", 47, "Male", "Type 2 Diabetes", 104, datetime(2026, 2, 18), "Recovered"),
        Patient(16, "Sarah Jenkins", 26, "Female", "Dengue Fever", 104, datetime(2026, 3, 5), "Recovered"),

        # Orthopedics
        Patient(17, "Vikramaditya", 31, "Male", "Fracture", 105, datetime(2026, 1, 30), "Recovered"),
        Patient(18, "Meena Kumari", 65, "Female", "Osteoarthritis", 105, datetime(2026, 2, 8), "Under Treatment"),
        Patient(19, "Robert Downey", 42, "Male", "Fracture", 105, datetime(2026, 2, 28), "Recovered"),
        Patient(20, "Deepika Padukone", 36, "Female", "Osteoarthritis", 105, datetime(2026, 3, 8), "Recovered"),
        
        # Corrupted / Missing sample record for validation demonstration
        Patient(21, "Invalid Record", -5, "Male", None, 101, datetime(2026, 3, 10), "Under Treatment")
    ]
    return doctors, patients


# ==========================================
# 3. STREAMLIT APPLICATION INTERFACE
# ==========================================

st.set_page_config(page_title="Hospital Patient Analytics", layout="wide")

st.title("🏥 Hospital Patient Record Analytics System")
st.write("An enterprise healthcare dashboard to track patient records, disease statistics, doctor performance, and admission trends.")

# Load & Process Data
doctors, patients = get_hospital_data()
analytics = AnalyticsSystem(patients, doctors)

cleaned_patients = analytics.validate_and_clean_data()
disease_stats = analytics.compute_disease_stats(cleaned_patients)
doctor_stats = analytics.compute_doctor_performance(cleaned_patients)
monthly_admissions = analytics.compute_monthly_admissions(cleaned_patients)

# --- TOP KPI METRIC CARDS ---
total_valid_patients = len(cleaned_patients)
total_recovered = sum(1 for p in cleaned_patients if p.status == "Recovered")
overall_recovery_rate = (total_recovered / total_valid_patients) * 100
top_doctor = doctor_stats[0]["Doctor Name"]

col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
col_kpi1.metric("Total Valid Patients", f"{total_valid_patients} Records")
col_kpi2.metric("Overall Hospital Recovery Rate", f"{overall_recovery_rate:.1f}%")
col_kpi3.metric("Top Performing Physician", top_doctor)

st.divider()

# --- SIDEBAR FILTERS ---
st.sidebar.header("🔍 Record Filters")
disease_list = sorted(list(set(p.disease for p in cleaned_patients)))
selected_disease = st.sidebar.selectbox("Filter by Disease", ["All Diseases"] + disease_list)
status_filter = st.sidebar.radio("Patient Status", ["All", "Recovered", "Under Treatment", "Transferred"])

# Filter logic for dynamic table viewing
filtered_patients = cleaned_patients
if selected_disease != "All Diseases":
    filtered_patients = [p for p in filtered_patients if p.disease == selected_disease]
if status_filter != "All":
    filtered_patients = [p for p in filtered_patients if p.status == status_filter]

# --- TABBED INTERFACE ---
tab1, tab2, tab3, tab4 = st.tabs(["📊 Disease Analytics", "👨‍⚕️ Doctor Performance", "📅 Admission Trends", "📋 Patient Directory & Export"])

with tab1:
    st.subheader("Disease Frequency & Recovery Rates")
    
    # Disease Bar Chart
    st.write("### 📈 Cases Distribution per Disease")
    chart_data = {d["Disease Name"]: d["Total Cases"] for d in disease_stats}
    st.bar_chart(chart_data)
    
    st.write("### 📜 Disease Statistical Breakdown")
    st.dataframe(disease_stats, use_container_width=True)

with tab2:
    st.subheader("Physician Performance & Success Analysis")
    st.dataframe(doctor_stats, use_container_width=True)

with tab3:
    st.subheader("Monthly Hospital Admission Trends")
    st.write("### 🗓️ Patient Admissions Timeline")
    st.bar_chart(monthly_admissions)

with tab4:
    st.subheader("Filtered Patient Directory")
    
    # Format list of patient objects into clean dictionaries
    patient_table = [{
        "Patient ID": p.patient_id,
        "Name": p.name,
        "Age": p.age,
        "Gender": p.gender,
        "Diagnosed Disease": p.disease,
        "Assigned Doctor ID": p.doctor_id,
        "Admission Date": p.admission_date.strftime("%Y-%m-%d"),
        "Current Status": p.status
    } for p in filtered_patients]
    
    st.dataframe(patient_table, use_container_width=True)
    
    st.divider()
    st.subheader("💾 Export Health Summary")
    
    # Custom CSV Generation
    csv_lines = ["Patient ID,Name,Age,Gender,Disease,Doctor ID,Admission Date,Status"]
    for row in patient_table:
        csv_lines.append(f"{row['Patient ID']},{row['Name']},{row['Age']},{row['Gender']},{row['Diagnosed Disease']},{row['Assigned Doctor ID']},{row['Admission Date']},{row['Current Status']}")
    
    csv_string = "\n".join(csv_lines)

    st.download_button(
        label="📥 Download Filtered Patient Report (CSV)",
        data=csv_string,
        file_name="hospital_patient_analytics.csv",
        mime="text/csv"
    )