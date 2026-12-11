
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PITWALL AI | Future Race Predictor",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"

# ==========================================
# LOAD MODEL AND DATA
# ==========================================

@st.cache_resource
def load_model_assets():
    model = joblib.load(MODEL_DIR / "gradient_boosting_model.joblib")
    preprocessor = joblib.load(MODEL_DIR / "preprocessor.joblib")
    features = joblib.load(MODEL_DIR / "features.joblib")
    return model, preprocessor, features

@st.cache_data
def load_history():
    path = BASE_DIR / "notebooks" / "outputs" / "f1_feature_engineered.csv"
    return pd.read_csv(path)

model, preprocessor, features = load_model_assets()
history_df = load_history()

# ==========================================
# CIRCUIT NAME LOOKUP
# ==========================================

def get_circuit_options():
    circuit_file = DATA_DIR / "circuits.csv"

    if circuit_file.exists():
        circuits = pd.read_csv(circuit_file)

        if "circuitId" in circuits.columns and "name" in circuits.columns:
            circuits["circuitId"] = pd.to_numeric(
                circuits["circuitId"], errors="coerce"
            )
            circuits = circuits.dropna(subset=["circuitId", "name"])

            return {
                str(row["name"]): int(row["circuitId"])
                for _, row in circuits.iterrows()
            }

    if "circuit_name" in history_df.columns:
        return {
            str(name): int(cid)
            for cid, name in history_df[
                ["circuitId", "circuit_name"]
            ].dropna().drop_duplicates().values
        }

    return {
        f"Circuit ID {int(cid)}": int(cid)
        for cid in sorted(history_df["circuitId"].dropna().unique())
    }

circuit_options = get_circuit_options()

# ==========================================
# PREMIUM PITWALL DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #090B10;
    color: #F5F5F5;
}

[data-testid="stSidebar"] {
    display: none !important;
}

[data-testid="stSidebarCollapsedControl"] {
    display: none !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}

.pitwall-header {
    background: linear-gradient(110deg, #171B24, #351015);
    border: 1px solid #38313A;
    border-left: 5px solid #D71920;
    border-radius: 16px;
    padding: 25px 30px;
    margin-bottom: 28px;
}

.logo {
    font-size: 32px;
    font-weight: 900;
    letter-spacing: 2px;
    color: white;
}

.subtitle {
    color: #A5A9B3;
    font-size: 12px;
    letter-spacing: 3px;
}

.section-label {
    color: #FF424B;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
}

.metric-card {
    background: #171B24;
    border: 1px solid #292E39;
    border-radius: 13px;
    padding: 20px;
}

div.stButton > button {
    background: #D71920;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 48px;
    font-weight: 800;
    width: 100%;
}

div.stButton > button:hover {
    background: #F02B34;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="pitwall-header">
    <div class="logo">🏎️ PITWALL AI</div>
    <div class="subtitle">FORMULA 1 INTELLIGENCE</div>
    <br>
    <div style="color:#48D597;font-weight:bold;">
        ● AI SYSTEM ONLINE
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# HERO
# ==========================================

st.markdown(
    '<div class="section-label">FUTURE RACE INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.title("Predict The Next Race.")
st.write(
    "Predict Formula 1 race finishing positions using "
    "qualifying information and historical performance."
)

# ==========================================
# MODEL INFORMATION
# ==========================================

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div style="color:#A5A9B3;">AI MODEL</div>
        <h3 style="color:white;">Gradient Boosting</h3>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div style="color:#A5A9B3;">PREDICTION</div>
        <h3 style="color:white;">Race Finishing Order</h3>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div style="color:#A5A9B3;">HISTORICAL DATA</div>
        <h3 style="color:white;">1994–2024</h3>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# RACE CONFIGURATION
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-label">01 / RACE CONFIGURATION</div>',
    unsafe_allow_html=True
)

st.subheader("Select Upcoming Grand Prix")

col1, col2 = st.columns(2)

with col1:
    season = st.selectbox(
        "Select Season",
        options=[2026, 2027, 2028, 2029, 2030],
        index=0
    )

with col2:
    selected_circuit = st.selectbox(
        "Select Circuit",
        options=list(circuit_options.keys())
    )

selected_circuit_id = circuit_options[selected_circuit]


# ==========================================
# DRIVER LINEUP AND STARTING GRID
# ==========================================

driver_data = (
    history_df[["driverId", "forename", "surname"]]
    .dropna()
    .drop_duplicates(subset=["driverId"])
)

driver_data["Driver"] = (
    driver_data["forename"] + " " + driver_data["surname"]
)

driver_options = sorted(driver_data["Driver"].unique().tolist())

constructor_options = sorted(
    history_df["constructor_name"].dropna().unique().tolist()
)

st.write(
    "Enter the drivers participating in the selected Grand Prix "
    "and their confirmed starting grid positions."
)

# Start with 20 empty driver rows

# ==========================================
# 2026 DRIVER AND CONSTRUCTOR LINEUP
# ==========================================

driver_team_map = {
    "Oscar Piastri": "McLaren",
    "Lando Norris": "McLaren",
    "Charles Leclerc": "Ferrari",
    "Lewis Hamilton": "Ferrari",
    "Max Verstappen": "Red Bull Racing",
    "Isack Hadjar": "Red Bull Racing",
    "George Russell": "Mercedes",
    "Kimi Antonelli": "Mercedes",
    "Lance Stroll": "Aston Martin",
    "Fernando Alonso": "Aston Martin",
    "Esteban Ocon": "Haas",
    "Oliver Bearman": "Haas",
    "Arvid Lindblad": "Racing Bulls",
    "Liam Lawson": "Racing Bulls",
    "Alexander Albon": "Williams",
    "Carlos Sainz": "Williams",
    "Pierre Gasly": "Alpine",
    "Franco Colapinto": "Alpine",
    "Nico Hulkenberg": "Audi",
    "Gabriel Bortoleto": "Audi",
    "Sergio Perez": "Cadillac",
    "Valtteri Bottas": "Cadillac"
}
# Map driver names to historical driver IDs
driver_id_map = dict(
    zip(driver_data["Driver"], driver_data["driverId"])
)

# Map constructor names to historical constructor IDs
constructor_id_map = (
    history_df.dropna(subset=["constructor_name", "constructorId"])
    .drop_duplicates("constructor_name")
    .set_index("constructor_name")["constructorId"]
    .to_dict()
)


# ==========================================
# SINGLE DRIVER SELECTION
# ==========================================

st.subheader("Select Driver")

driver = st.selectbox(
    "Choose Driver",
    options=[""] + list(driver_team_map.keys()),
    key="single_driver"
)

constructor = driver_team_map.get(driver, "")

if driver:
    st.success(f"Constructor: {constructor}")
else:
    st.info("Select a driver to display their constructor.")

grid_position = st.number_input(
    "Starting Grid Position",
    min_value=1,
    max_value=22,
    value=1,
    step=1
)

edited_grid = pd.DataFrame([{
    "Driver": driver,
    "Constructor": constructor,
    "Grid Position": grid_position
}])


# ==========================================
# PREDICTION STATUS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-label">03 / AI RACE FORECAST</div>',
    unsafe_allow_html=True
)

st.subheader("Race Prediction")

if st.button("🏁 Predict Finishing Position", use_container_width=True):

    if not driver:
        st.warning("Please select a driver first.")

    else:
        # Find the selected driver's historical ID
        driver_id = driver_id_map.get(driver, -1)

        # Find the selected constructor's historical ID
        constructor_id = constructor_id_map.get(constructor, -1)

        # Historical records before the selected season
        previous_data = history_df[
            history_df["year"] < season
        ].copy()

        driver_history = previous_data[
            previous_data["driverId"] == driver_id
        ].sort_values(["year", "round"])

        constructor_history = previous_data[
            previous_data["constructorId"] == constructor_id
        ]

        circuit_history = previous_data[
            previous_data["circuitId"] == selected_circuit_id
        ]

        driver_circuit_history = driver_history[
            driver_history["circuitId"] == selected_circuit_id
        ]

        # Historical performance statistics
        overall_average = previous_data["finish_position"].mean()

        driver_average = (
            driver_history["finish_position"].mean()
            if not driver_history.empty else overall_average
        )

        previous_finish = (
            driver_history["finish_position"].iloc[-1]
            if not driver_history.empty else driver_average
        )

        constructor_average = (
            constructor_history["finish_position"].mean()
            if not constructor_history.empty else overall_average
        )

        circuit_average = (
            driver_circuit_history["finish_position"].mean()
            if not driver_circuit_history.empty else driver_average
        )

        # Use historical circuit calendar values as estimates
        calendar_data = history_df[
            history_df["circuitId"] == selected_circuit_id
        ]

        if calendar_data.empty:
            estimated_round = int(history_df["round"].median())
            estimated_month = int(history_df["race_month"].median())
            estimated_day = int(history_df["race_day"].median())
        else:
            estimated_round = int(calendar_data["round"].median())
            estimated_month = int(calendar_data["race_month"].median())
            estimated_day = int(calendar_data["race_day"].median())

        # Build one future-race input row
        prediction_input = pd.DataFrame([{
            "year": season,
            "round": estimated_round,
            "circuitId": selected_circuit_id,
            "driverId": driver_id,
            "constructorId": constructor_id,
            "grid": grid_position,
            "race_month": estimated_month,
            "race_day": estimated_day,
            "previous_finish_position": previous_finish,
            "driver_avg_finish": driver_average,
            "driver_previous_races": len(driver_history),
            "constructor_avg_finish": constructor_average,
            "constructor_previous_races": len(constructor_history),
            "driver_circuit_avg_finish": circuit_average,
            "driver_circuit_previous_races": len(driver_circuit_history)
        }])

        # Match the model's original feature order
        prediction_input = prediction_input[features]

        # Transform and predict
        processed_input = preprocessor.transform(prediction_input)
        predicted_position = model.predict(processed_input)[0]

        st.success("Prediction generated!")

        st.metric(
            "Predicted Finishing Position",
            f"P{max(1, round(predicted_position))}"
        )

        st.caption(
            f"Raw model estimate: {predicted_position:.2f}. "
            "Calendar round, month and day are historical circuit estimates."
        )
