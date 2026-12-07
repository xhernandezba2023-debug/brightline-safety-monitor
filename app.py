import streamlit as st

from src.database import (
    initialize_database,
    seed_crossings,
    get_crossings,
    get_events
)

from src.event_processor import process_event, EVENT_TYPES
from src.risk_engine import assess_crossing
from src.recommendation_engine import generate_recommendation 
from src.database import (
    save_recommendation,
    get_recommendations,
    review_recommendation
) 
from src.database import resolve_event 


# Initialize database
initialize_database()
seed_crossings()

# Page configuration
st.set_page_config(
    page_title="Brightline Crossing Safety Monitor",
    page_icon="🚆",
    layout="wide"
)

st.title("Brightline Crossing Safety Monitor")

st.caption(
    "Simulated railroad crossing monitoring and risk assessment system"
)

st.warning(
    "Prototype only. All crossing data and safety scores "
    "are simulated and do not represent actual railroad safety."
)

# Dashboard overview
st.header("Crossing Safety Overview")

crossings = get_crossings()

columns = st.columns(len(crossings))

for column, crossing in zip(columns, crossings):

    assessment = assess_crossing(crossing["crossing_id"])

    with column:
        st.metric(
            label=crossing["name"],
            value=f'{assessment["safety_score"]}/100'
        )

        st.caption(crossing["location"])

        risk = assessment["risk_level"]

        if risk == "High risk":
            st.error(risk)

        elif risk == "Needs attention":
            st.warning(risk)

        else:
            st.success(risk) 
st.divider()
st.header("Report a Crossing Event")

st.info("""
**Example Event Submission**

- **Crossing:** FTL-001 (Fort Lauderdale)
- **Equipment ID:** SIG-002
- **Event Type:** Communication failure
- **Description:** The warning signal failed to communicate.

Use the same Equipment ID when reporting repeated
malfunctions involving the same equipment.
""")
 
crossing_options = {
    crossing["name"]: crossing["crossing_id"]
    for crossing in crossings
}

with st.form("event_form"):

    selected_crossing = st.selectbox(
        "Select Crossing",
        list(crossing_options.keys())
    )

    equipment_id = st.text_input(
        "Equipment ID",
        placeholder="SIG-001"
    )

    event_type = st.selectbox(
        "Event Type",
        list(EVENT_TYPES.keys())
    )

    description = st.text_area(
        "Event Description"
    )

    submitted = st.form_submit_button("Record Event")

    if submitted:
        try:
            event_id = process_event(
                crossing_options[selected_crossing],
                equipment_id,
                event_type,
                description
            )

        except ValueError as error:
            st.error(str(error))

        else:
            st.session_state["event_message"] = (
                f"Event {event_id} recorded successfully!"
            )
            st.rerun()

if "event_message" in st.session_state:
    st.success(st.session_state.pop("event_message")) 

st.divider()
st.header("Crossing Equipment History")

history_crossing = st.selectbox(
    "Select Crossing to View History",
    list(crossing_options.keys()),
    key="history_crossing"
)

history_id = crossing_options[history_crossing]

events = get_events(history_id)

if events:
    st.dataframe(events, use_container_width=True)

else:
    st.info("No events recorded for this crossing.") 

active_events = [
    event for event in events
    if event["status"] == "Active"
]

if active_events:

    st.subheader("Resolve Equipment Incidents")

    event_options = {
        f'Event {event["event_id"]} - '
        f'{event["equipment_id"]} - '
        f'{event["event_type"]}': event["event_id"]
        for event in active_events
    }

    selected_event = st.selectbox(
        "Select an Incident to Resolve",
        list(event_options.keys())
    )

    confirmed = st.checkbox(
        "Confirm that the simulated incident has been resolved."
    )

    if st.button("Mark as Resolved", disabled=not confirmed):

        try:
            resolve_event(event_options[selected_event])
            st.rerun()

        except ValueError as error:
            st.error(str(error))



st.divider()
st.header("Safety Alerts")

alerts_found = False

for crossing in crossings:

    assessment = assess_crossing(crossing["crossing_id"])

    if assessment["risk_level"] == "High risk":
        alerts_found = True

        st.error(
            f'{crossing["name"]}: High recorded risk. '
            f'Score: {assessment["safety_score"]}/100'
        )

    for equipment_id, count in assessment["recurring_failures"].items():

        alerts_found = True

        st.warning(
            f'{crossing["name"]}: Equipment {equipment_id} '
            f'has {count} recorded malfunctions.'
        )

if not alerts_found:
    st.info("No active risk alerts or recurring failure flags.") 


st.divider()
st.header("Maintenance Recommendations")

st.caption(
    "Automated recommendations based on recorded equipment "
    "history and risk assessment. Human review is required."
)

recommendation_crossing = st.selectbox(
    "Select Crossing for Recommendations",
    list(crossing_options.keys()),
    key="recommendation_crossing"
)

crossing_id = crossing_options[recommendation_crossing]

if st.button("Generate Recommendations"):

    recommendations = generate_recommendation(crossing_id)
    events = get_events(crossing_id)

    if events:
        latest_event_id = events[0]["event_id"]

        for recommendation in recommendations:
            save_recommendation(
                latest_event_id,
                recommendation
            )

        st.success("Recommendations generated and saved.")

    else:
        for recommendation in recommendations:
            st.info(recommendation)


# Display saved recommendations
saved_recommendations = get_recommendations(crossing_id)

for record in saved_recommendations:

    with st.container(border=True):

        st.write(record["recommendation"])

        st.caption(
            f'Source: {record["source"]} | '
            f'Generated: {record["timestamp"]}'
        )

        status = record["review_status"]
        rec_id = record["recommendation_id"]

        if status == "Pending":

            st.warning("Pending Review")

            col1, col2 = st.columns(2)

            with col1:
                if st.button(
                    "Approve",
                    key=f"approve_{rec_id}"
                ):
                    review_recommendation(rec_id, "Approved")
                    st.rerun()

            with col2:
                if st.button(
                    "Reject",
                    key=f"reject_{rec_id}"
                ):
                    review_recommendation(rec_id, "Rejected")
                    st.rerun()

        elif status == "Approved":
            st.success("Approved")
            st.caption(f'Reviewed: {record["reviewed_at"]}')

        elif status == "Rejected":
            st.error("Rejected")
            st.caption(f'Reviewed: {record["reviewed_at"]}') 

