import streamlit as st
import pandas as pd

st.title("Assignment 2: Role-based vs Chain-of-Thought Prompting")
st.write("This app compares role-based and step-by-step reasoning prompts using the example of photosynthesis.")

# ---- Prompts ----
role_based_prompt = "You are a high school biology teacher. Explain photosynthesis to students in simple words."
chain_of_thought_prompt = "Explain photosynthesis step by step, reasoning each step clearly."

# ---- Pre-generated model outputs (can be replaced with Hugging Face pipeline if needed) ----
rb_output = (
    "Photosynthesis is how plants make food using sunlight. In leaf cells, chloroplasts with chlorophyll capture light. "
    "Plants take in carbon dioxide (CO₂) from the air and water (H₂O) from the roots. Using light energy, they turn CO₂ and H₂O "
    "into sugar (glucose) and release oxygen (O₂). It happens in two stages: light reactions (make energy and release O₂) "
    "and the Calvin cycle (uses that energy to build sugar)."
)

cot_output = (
    "1) Light capture: chlorophyll in thylakoids absorbs light. "
    "2) Water splitting: H₂O → electrons + H⁺ + O₂ (oxygen released). "
    "3) Electron transport: energized electrons drive ATP and NADPH formation. "
    "4) Carbon fixation: Rubisco attaches CO₂ to RuBP to form 3-PGA. "
    "5) Reduction: ATP/NADPH convert 3-PGA to G3P. "
    "6) Sugar assembly: some G3P becomes glucose and other carbs. "
    "7) Regeneration: remaining G3P regenerates RuBP to continue the cycle. "
    "Big picture: light reactions provide energy; Calvin cycle builds sugars."
)

# ---- Reflections ----
rb_reflection = "The role sets tone and audience; the response is simpler, analogy-friendly, and avoids heavy jargon."
cot_reflection = "Stepwise framing improves structure and completeness; more technical but very organized."

# ---- Create DataFrame ----
data = [
    {
        "Prompt Type": "Role-based",
        "Prompt (exact text)": role_based_prompt,
        "Model Output (concise)": rb_output,
        "Reflection (1–2 lines)": rb_reflection,
    },
    {
        "Prompt Type": "Chain-of-thought (step-by-step)",
        "Prompt (exact text)": chain_of_thought_prompt,
        "Model Output (concise)": cot_output,
        "Reflection (1–2 lines)": cot_reflection,
    },
]

df = pd.DataFrame(data)

# ---- Display table on web page ----
st.subheader("Deliverables Table")
st.dataframe(df, use_container_width=True)
