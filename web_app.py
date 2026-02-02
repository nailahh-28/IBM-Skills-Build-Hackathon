import streamlit as st
import sys
import os

# Ensure src is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import build_graph

st.set_page_config(page_title="Traffic Analysis Agent", layout="wide")

st.title("🚦 Agentic AI System for Traffic Congestion Analysis")
st.markdown("Enter your query below to analyze traffic patterns using our multi-agent system.")

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input
if prompt := st.chat_input("Explain congestion at S4 on corridor C001 during 8 AM peak hour."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process
    with st.chat_message("assistant"):
        with st.spinner("Agents are analyzing traffic data..."):
            try:
                app = build_graph()
                initial_state = {
                    "user_input": prompt,
                    "session_id": "streamlit-session"
                }
                
                # Execute Graph
                result = app.invoke(initial_state)
                response = result.get("final_narrative", "Analysis failed to produce a narrative.")
                
                # Show additional details in an expander
                with st.expander("View Agent Reasoning"):
                    st.json({
                        "Initial Plan": result.get("llm_initial_plan"),
                        "Metrics": result.get("traffic_metrics"),
                        "Causes": result.get("congestion_causes")
                    })
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
                
            except Exception as e:
                st.error(f"Error executing agent workflow: {e}")
