# ⚡ Home Solar Panel Estimator – Pakistan

A modern, high-fidelity fintech-style web application built with Streamlit and Scikit-Learn. This tool estimates the number of solar panels a Pakistani household needs based on environmental and usage factors, and calculates an estimated hardware cost and monthly savings range.

## 📸 Interface Preview

### Input & Panel Selection Layout
![Interface 1](assets/interface1.png)
![Interface 2](assets/interface2.png)

### Estimation Results
![Output Results](assets/output.png)

---

## 🧠 Machine Learning Approach: Multiple Linear Regression

The core estimation logic is powered by a **Multiple Linear Regression** model trained on simulated/collected household energy data.

### The Dataset & Features
The model predicts required solar capacity based on 7 key features:
1. **Temperature (°C)** & **Humidity (%)**: Environmental factors affecting baseline cooling/heating needs.
2. **Square Footage**: The physical size of the home.
3. **Occupancy**: Number of people living in the house.
4. **Target Coverage (%)**: How much of their electricity consumption the user wants offset by solar.
5. **HVAC Usage**: Boolean toggle for heavy Air Conditioning/Heating use.
6. **Lighting Usage**: Boolean toggle for heavy lighting use.

### Addressing the Low Accuracy Score & Uncertainty
During model evaluation, the Multiple Linear Regression model may exhibit a relatively low $R^2$ accuracy score. **This is expected and mathematically honest for this specific domain.**

**Why is the score low?**
Household energy consumption is highly non-linear and influenced by latent variables that a simple 7-feature dataset cannot perfectly capture. Factors like home insulation quality, exact appliance wattage, individual behavioral habits, and roof shading play massive roles in actual power generation and consumption. 

**How we handle this practically:**
Instead of pretending the model is perfectly accurate and giving the user a misleading single-point estimate (e.g., "You need exactly 12 panels"), the application leans into statistical uncertainty:
- We calculate the model's **Mean Absolute Error (MAE)** (approximately ~4.07 panels).
- We apply this MAE to create a **bounded range** (`Lower Bound` to `Upper Bound`).
- The user sees a realistic range (e.g., *10–14 panels*) which provides a safe, conservative buffer for real-world purchasing decisions.

---

## 💰 Financial & Market Logic

The calculator integrates market-calibrated logic tailored for the Pakistani solar market:
- **Tiered Hardware Selection**: Users can select between Entry (P-Type), Mainstream (N-Type TOPCon), and Premium (N-Type Bifacial) panels.
- **Dynamic Pricing**: Calculates base hardware costs (PKR) dynamically based on current per-watt market averages (e.g., 38–43 PKR/watt for TOPCon).
- **Savings Projection**: Estimates monthly PKR savings assuming an average Tier-2 residential electricity slab rate.

---

## 💻 Tech Stack & Design

- **Frontend**: Streamlit (Python)
- **UI/UX**: Custom injected CSS to override Streamlit's default components, providing a dark-mode, premium fintech aesthetic (inspired by modern financial calculators). Features a responsive, dual-column layout with a fixed hero image on desktop.
- **Backend/ML**: `scikit-learn`, `pandas`, `numpy`, `joblib`

---

## 🚀 Installation & Local Deployment

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd Solar-Panel-Estimator
   ```

2. **Set up a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure the model exists:**
   Make sure `energy_consumption_model.pkl` is located inside the `App/` directory.

5. **Run the Streamlit App:**
   ```bash
   streamlit run App/app.py
   ```

---
*Disclaimer: Estimates are for planning purposes only. Actual solar needs depend heavily on specific roof orientation, geographic shading, and exact inverter efficiencies.*
