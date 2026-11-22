
import html
import requests
import pandas as pd
import plotly.express as px
import streamlit as st
import folium

from streamlit_folium import st_folium

from theme import apply_theme

from database import (
    initialize_database,
    get_incidents,
    add_incident,
    update_incident_status,
    get_resources,
    add_resource,
    get_prioritized_incidents,
    get_nearest_resources,
    calculate_priority,
)

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="ReliefConnect | Emergency Response",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_database()
apply_theme()


# ==========================================================
# PREMIUM DESIGN
# ==========================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: linear-gradient(135deg, #080c18, #10182d, #111e35);
        font-family: Inter, sans-serif;
    }

    [data-testid="stSidebar"] {
        background: #0d1426;
        border-right: 1px solid #263451;
    }

    h1, h2, h3 {
        color: #f5f8ff !important;
        font-weight: 750 !important;
    }

    p, label, .stMarkdown {
        color: #cbd5e1;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #18233c, #10192b);
        border: 1px solid #2d3c5a;
        padding: 18px;
        border-radius: 16px;
    }

    [data-testid="stMetricValue"] {
        color: #67e8f9;
        font-weight: 800;
    }

    .hero {
        padding: 30px;
        border-radius: 22px;
        margin-bottom: 24px;
        background:
            radial-gradient(circle at 90% 10%, #0e749055, transparent 35%),
            linear-gradient(120deg, #1e2b52, #111b32);
        border: 1px solid #34486a;
    }

    .hero-label {
        color: #5eead4;
        letter-spacing: 2px;
        font-size: 12px;
        font-weight: 800;
    }

    .hero-title {
        font-size: 34px;
        font-weight: 800;
        color: white;
        margin: 10px 0;
    }

    .hero-subtitle {
        color: #cbd5e1;
        font-size: 15px;
    }

    .section-card {
        background: #121c30;
        border: 1px solid #2b3b58;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .stButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(100deg, #4f46e5, #0891b2);
        color: white;
        border: 1px solid #526bd0;
        border-radius: 10px;
        min-height: 42px;
        font-weight: 700;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        border-color: #5eead4;
        color: white;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #293957;
        border-radius: 12px;
    }

    footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def show_hero(label, title, subtitle):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-label">{html.escape(label)}</div>
            <div class="hero-title">{html.escape(title)}</div>
            <div class="hero-subtitle">{html.escape(subtitle)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def load_incidents():
    data = get_incidents()
    return data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)


def load_resources():
    data = get_resources()
    return data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)


def valid_coordinates(lat, lon):
    try:
        lat, lon = float(lat), float(lon)
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (TypeError, ValueError):
        return False


def number(value):
    try:
        return int(float(value)) if pd.notna(value) else 0
    except (TypeError, ValueError):
        return 0


def normalize_columns(df, columns):
    for column in columns:
        if column not in df.columns:
            df[column] = None
    return df


def style_chart(fig, height=350):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#dce5ff"),
        margin=dict(l=15, r=15, t=45, b=15),
    )
    fig.update_xaxes(gridcolor="rgba(150,170,220,0.15)")
    fig.update_yaxes(gridcolor="rgba(150,170,220,0.15)")
    return fig


def fetch_driving_route(start_lat, start_lon, end_lat, end_lon):
    url = (
        "https://router.project-osrm.org/route/v1/driving/"
        f"{start_lon},{start_lat};{end_lon},{end_lat}"
    )

    try:
        response = requests.get(
            url,
            params={"overview": "full", "geometries": "geojson"},
            timeout=10,
        )
        response.raise_for_status()
        route = response.json()["routes"][0]

        coordinates = [
            [lat, lon]
            for lon, lat in route["geometry"]["coordinates"]
        ]

        return (
            coordinates,
            round(route["distance"] / 1000, 2),
            round(route["duration"] / 60, 1),
        )
    except (requests.RequestException, KeyError, IndexError, ValueError, TypeError):
        return None, None, None


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:
    st.markdown(
        """
        <div style="padding:10px 0 22px 0;">
            <div style="font-size:34px;">🚨</div>
            <div style="font-size:25px;font-weight:800;color:white;">
                Relief<span style="color:#5eead4;">Connect</span>
            </div>
            <div style="font-size:10px;letter-spacing:2px;color:#94a3b8;">
                EMERGENCY RESPONSE PLATFORM
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "NAVIGATION",
        [
            "Command Center",
            "Emergency Map",
            "Report Emergency",
            "Incident Management",
            "AI Priority Center",
            "Smart Emergency Routing",
            "Automatic Resource Allocation",
            "Resources & Inventory",
            "Volunteer Hub",
            "AI Relief Assistant",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown("### 🟢 System Status")
    st.caption("Local prototype")
    st.caption("Database-backed incident and inventory records")
    st.caption("For educational demonstration only.")


# ==========================================================
# LOAD DATABASE DATA
# ==========================================================

incidents = normalize_columns(
    load_incidents(),
    [
        "id", "title", "category", "location", "severity",
        "people", "status", "description", "created_at",
        "latitude", "longitude",
    ],
)

resources = normalize_columns(
    load_resources(),
    ["id", "item", "quantity", "location", "latitude", "longitude"],
)


# ==========================================================
# COMMAND CENTER
# ==========================================================

if page == "Command Center":

    show_hero(
        "LIVE RELIEF OPERATIONS",
        "Command Center",
        "Monitor emergencies, affected people, incident priorities, and relief inventory.",
    )

    active = incidents["status"].fillna("").astype(str).str.lower().isin(
        ["open", "in progress", "active", "pending"]
    ).sum()

    critical = incidents["severity"].fillna("").astype(str).str.lower().isin(
        ["critical", "high"]
    ).sum()

    affected = pd.to_numeric(
        incidents["people"], errors="coerce"
    ).fillna(0).sum()

    stock = pd.to_numeric(
        resources["quantity"], errors="coerce"
    ).fillna(0).sum()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Incidents", f"{len(incidents):,}")
    c2.metric("Active Incidents", f"{active:,}")
    c3.metric("High / Critical", f"{critical:,}")
    c4.metric("People Affected", f"{int(affected):,}")

    st.markdown("## Situation Overview")

    left, right = st.columns(2)

    with left:
        st.markdown("### Incident Severity")

        if not incidents.empty:
            data = incidents["severity"].fillna("Unspecified").value_counts()
            fig = px.pie(
                values=data.values,
                names=data.index,
                hole=0.65,
                color_discrete_sequence=[
                    "#ef4444", "#f97316", "#eab308", "#14b8a6", "#64748b"
                ],
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )
        else:
            st.info("No incidents reported yet.")

    with right:
        st.markdown("### Incident Status")

        if not incidents.empty:
            data = incidents["status"].fillna("Unspecified").value_counts()
            fig = px.bar(
                x=data.index,
                y=data.values,
                labels={"x": "Status", "y": "Incidents"},
                text=data.values,
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )
        else:
            st.info("Status analytics will appear here.")

    left, right = st.columns(2)

    with left:
        st.markdown("### Emergency Categories")
        if not incidents.empty:
            data = incidents["category"].fillna("Other").value_counts()
            fig = px.bar(
                x=data.values,
                y=data.index,
                orientation="h",
                labels={"x": "Incidents", "y": "Category"},
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )
        else:
            st.info("No category data available.")

    with right:
        st.markdown("### Relief Inventory")
        st.metric("Resource entries", len(resources))
        st.metric("Total recorded stock", f"{int(stock):,}")

        if not resources.empty:
            data = resources.copy()
            data["quantity"] = pd.to_numeric(
                data["quantity"], errors="coerce"
            ).fillna(0)
            fig = px.bar(
                data,
                x="item",
                y="quantity",
                color="quantity",
                labels={"item": "Resource", "quantity": "Quantity"},
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )

    st.markdown("## Recent Incidents")

    if not incidents.empty:
        recent = incidents.sort_values(
            "created_at", ascending=False, na_position="last"
        )
        cols = [
            c for c in [
                "id", "title", "category", "severity",
                "location", "people", "status", "created_at",
            ] if c in recent.columns
        ]
        st.dataframe(
            recent[cols].head(10),
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("Use Report Emergency to add your first incident.")


# ==========================================================
# EMERGENCY MAP
# ==========================================================

elif page == "Emergency Map":

    show_hero(
        "GEOSPATIAL OPERATIONS",
        "Emergency Map",
        "Visualize recorded incidents and relief resources using map coordinates.",
    )

    show_incidents = st.checkbox("Show incidents", value=True)
    show_resources = st.checkbox("Show resources", value=True)
    dark_map = st.checkbox("Dark map style", value=False)

    valid_incidents = incidents[
        incidents.apply(
            lambda r: valid_coordinates(r["latitude"], r["longitude"]),
            axis=1,
        )
    ]

    valid_resources = resources[
        resources.apply(
            lambda r: valid_coordinates(r["latitude"], r["longitude"]),
            axis=1,
        )
    ]

    points = []

    if show_incidents:
        points += [
            [float(r["latitude"]), float(r["longitude"])]
            for _, r in valid_incidents.iterrows()
        ]

    if show_resources:
        points += [
            [float(r["latitude"]), float(r["longitude"])]
            for _, r in valid_resources.iterrows()
        ]

    center = (
        [
            sum(p[0] for p in points) / len(points),
            sum(p[1] for p in points) / len(points),
        ]
        if points else [28.6139, 77.2090]
    )

    if dark_map:
        relief_map = folium.Map(
            location=center,
            zoom_start=11,
            tiles="CartoDB dark_matter",
        )
    else:
        relief_map = folium.Map(
            location=center,
            zoom_start=11,
            tiles="OpenStreetMap",
        )

    if show_incidents:
        for _, r in valid_incidents.iterrows():
            severity = str(r["severity"]).lower()
            color = {
                "critical": "red",
                "high": "orange",
                "medium": "blue",
                "low": "green",
            }.get(severity, "cadetblue")

            folium.Marker(
                [float(r["latitude"]), float(r["longitude"])],
                tooltip=str(r["title"]),
                popup=html.escape(
                    f"{r['title']} | {r['severity']} | {r['status']}"
                ),
                icon=folium.Icon(color=color, icon="warning-sign"),
            ).add_to(relief_map)

    if show_resources:
        for _, r in valid_resources.iterrows():
            folium.Marker(
                [float(r["latitude"]), float(r["longitude"])],
                tooltip=str(r["item"]),
                popup=html.escape(
                    f"{r['item']} | Quantity: {r['quantity']}"
                ),
                icon=folium.Icon(color="green", icon="plus-sign"),
            ).add_to(relief_map)

    st_folium(
        relief_map,
        use_container_width=True,
        height=550,
        key="reliefconnect_map",
    )

    m1, m2 = st.columns(2)
    m1.metric("Mapped incidents", len(valid_incidents) if show_incidents else 0)
    m2.metric("Mapped resource locations", len(valid_resources) if show_resources else 0)

    st.caption(
        "Map markers use recorded coordinates. They are not verified live emergency locations."
    )


# ==========================================================
# REPORT EMERGENCY
# ==========================================================

elif page == "Report Emergency":

    show_hero(
        "COMMUNITY ALERT SYSTEM",
        "Report an Emergency",
        "Record an emergency so it can be reviewed in the incident dashboard.",
    )

    with st.form("report_emergency_form", clear_on_submit=True):

        title = st.text_input(
            "Incident title *",
            placeholder="Flooding near residential homes",
        )

        c1, c2 = st.columns(2)

        with c1:
            category = st.selectbox(
                "Emergency category",
                [
                    "Flood", "Medical", "Fire", "Food & Water",
                    "Shelter", "Rescue", "Infrastructure", "Other",
                ],
            )

            severity = st.selectbox(
                "Severity",
                ["Low", "Medium", "High", "Critical"],
                index=1,
            )

        with c2:
            location = st.text_input(
                "Location *",
                placeholder="Area, locality, or landmark",
            )

            people = st.number_input(
                "People affected",
                min_value=0,
                max_value=1000000,
                value=1,
            )

        st.markdown("### Location coordinates")

        col1, col2 = st.columns(2)

        with col1:
            lat_text = st.text_input("Latitude", placeholder="28.6139")

        with col2:
            lon_text = st.text_input("Longitude", placeholder="77.2090")

        description = st.text_area(
            "Description",
            placeholder="Explain what happened and what assistance is needed.",
        )

        submitted = st.form_submit_button(
            "🚨 Submit Emergency Report",
            use_container_width=True,
        )

        if submitted:

            if not title.strip() or not location.strip():
                st.error("Please enter both the incident title and location.")

            elif bool(lat_text.strip()) != bool(lon_text.strip()):
                st.error("Enter both latitude and longitude, or leave both empty.")

            elif (lat_text.strip() and not valid_coordinates(lat_text, lon_text)):
                st.error("Please enter valid latitude and longitude values.")

            else:
                lat = float(lat_text) if lat_text.strip() else None
                lon = float(lon_text) if lon_text.strip() else None

                try:
                    add_incident(
                        title.strip(),
                        category,
                        location.strip(),
                        severity,
                        int(people),
                        description.strip(),
                        lat,
                        lon,
                    )
                    st.success("Emergency report saved successfully.")
                    st.rerun()

                except Exception as exc:
                    st.error(f"Could not save the incident: {exc}")

    st.warning(
        "This prototype does not contact emergency services. "
        "For a real emergency in India, call 112."
    )


# ==========================================================
# INCIDENT MANAGEMENT
# ==========================================================

elif page == "Incident Management":

    show_hero(
        "INCIDENT CONTROL",
        "Incident Management",
        "Search, filter, review, and update recorded incidents.",
    )

    if incidents.empty:
        st.info("No incidents available. Report an emergency first.")

    else:
        c1, c2, c3 = st.columns(3)

        with c1:
            query = st.text_input("Search by title or location")

        with c2:
            severity_filter = st.selectbox(
                "Severity filter",
                ["All"] + sorted(
                    incidents["severity"].dropna().astype(str).unique().tolist()
                ),
            )

        with c3:
            status_filter = st.selectbox(
                "Status filter",
                ["All"] + sorted(
                    incidents["status"].dropna().astype(str).unique().tolist()
                ),
            )

        filtered = incidents.copy()

        if query.strip():
            match = (
                filtered["title"].fillna("").astype(str).str.contains(
                    query, case=False, na=False
                )
                | filtered["location"].fillna("").astype(str).str.contains(
                    query, case=False, na=False
                )
            )
            filtered = filtered[match]

        if severity_filter != "All":
            filtered = filtered[
                filtered["severity"].astype(str) == severity_filter
            ]

        if status_filter != "All":
            filtered = filtered[
                filtered["status"].astype(str) == status_filter
            ]

        st.markdown(f"### {len(filtered)} matching incidents")

        cols = [
            c for c in [
                "id", "title", "category", "location",
                "severity", "people", "status", "created_at",
            ] if c in filtered.columns
        ]

        st.dataframe(
            filtered[cols],
            use_container_width=True,
            hide_index=True,
        )

        if not filtered.empty:
            st.markdown("### Update incident status")

            options = {
                f"#{r['id']} — {r['title']}": r["id"]
                for _, r in filtered.iterrows()
            }

            selected_label = st.selectbox(
                "Choose incident",
                list(options.keys()),
            )

            new_status = st.selectbox(
                "New status",
                ["Open", "In Progress", "Resolved", "Closed"],
            )

            if st.button("Save status update", use_container_width=True):
                try:
                    update_incident_status(
                        options[selected_label],
                        new_status,
                    )
                    st.success("Incident status updated.")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Could not update status: {exc}")


# ==========================================================
# AI PRIORITY CENTER
# ==========================================================

elif page == "AI Priority Center":

    show_hero(
        "DECISION SUPPORT",
        "AI Emergency Prioritization",
        "Review incident priority scores and the factors affecting them.",
    )

    try:
        priority_records = get_prioritized_incidents()
        priority_df = pd.DataFrame(priority_records)

    except Exception as exc:
        priority_df = pd.DataFrame()
        st.error(f"Unable to load priority information: {exc}")

    if priority_df.empty:
        st.info("No priority records available. Report an emergency first.")

    else:
        priority_df = normalize_columns(
            priority_df,
            [
                "id", "title", "category", "severity", "ai_priority",
                "priority_score", "people", "status", "location",
                "priority_reasons",
            ],
        )

        open_df = priority_df[
            ~priority_df["status"].fillna("").astype(str).str.lower().isin(
                ["resolved", "closed"]
            )
        ]

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Active Incidents", len(open_df))

        c2.metric(
            "Critical Priority",
            int((open_df["ai_priority"] == "Critical").sum()),
        )

        c3.metric(
            "High Priority",
            int((open_df["ai_priority"] == "High").sum()),
        )

        c4.metric(
            "People Affected",
            f"{int(pd.to_numeric(open_df['people'], errors='coerce').fillna(0).sum()):,}",
        )

        st.markdown("## Ranked incident queue")

        display = priority_df.copy()

        display["Why this priority?"] = display["priority_reasons"].apply(
            lambda x: "; ".join(x) if isinstance(x, list) else str(x or "")
        )

        cols = [
            c for c in [
                "id", "title", "category", "severity",
                "ai_priority", "priority_score", "people",
                "status", "location", "Why this priority?",
            ] if c in display.columns
        ]

        st.dataframe(
            display[cols],
            use_container_width=True,
            hide_index=True,
        )

        chart_df = priority_df.copy()

        chart_df["priority_score"] = pd.to_numeric(
            chart_df["priority_score"], errors="coerce"
        ).fillna(0)

        chart_df["Incident"] = chart_df.apply(
            lambda r: f"#{r['id']} - {str(r['title'])[:30]}",
            axis=1,
        )

        fig = px.bar(
            chart_df.sort_values("priority_score"),
            x="priority_score",
            y="Incident",
            color="ai_priority",
            orientation="h",
            labels={"priority_score": "Priority score"},
        )

        st.plotly_chart(
            style_chart(fig, max(350, len(chart_df) * 45)),
            use_container_width=True,
        )

        st.warning(
            "Priority scores are decision-support estimates, not a substitute "
            "for professional medical triage or official emergency procedures. "
            "Human review is required."
        )


# ==========================================================
# SMART EMERGENCY ROUTING
# ==========================================================

elif page == "Smart Emergency Routing":

    show_hero(
        "RESOURCE DISPATCH SUPPORT",
        "Smart Emergency Routing",
        "Identify nearby stocked resources and request a road route to an incident.",
    )

    route_incidents = incidents[
        incidents.apply(
            lambda r: valid_coordinates(r["latitude"], r["longitude"]),
            axis=1,
        )
    ].copy()

    route_resources = resources[
        resources.apply(
            lambda r: valid_coordinates(r["latitude"], r["longitude"]),
            axis=1,
        )
    ].copy()

    if route_incidents.empty:
        st.warning(
            "No incidents have valid coordinates. Add coordinates when reporting an incident."
        )

    elif route_resources.empty:
        st.warning(
            "No resources have valid coordinates. Add resource locations and coordinates."
        )

    else:
        selected_id = st.selectbox(
            "Select incident",
            route_incidents["id"].tolist(),
            format_func=lambda value: next(
                f"#{r['id']} — {r['title']} ({r['location']})"
                for _, r in route_incidents.iterrows()
                if r["id"] == value
            ),
        )

        incident = route_incidents[
            route_incidents["id"] == selected_id
        ].iloc[0]

        resource_names = ["Any resource"] + sorted(
            route_resources["item"].dropna().astype(str).unique().tolist()
        )

        resource_filter = st.selectbox(
            "Resource needed",
            resource_names,
        )

        try:
            matches = get_nearest_resources(
                int(selected_id),
                None if resource_filter == "Any resource" else resource_filter,
            )

            matches_df = pd.DataFrame(matches)

        except Exception as exc:
            matches_df = pd.DataFrame()
            st.error(f"Could not find nearby resources: {exc}")

        if matches_df.empty:
            st.info("No matching stocked resources were found.")

        else:
            st.markdown("## Nearby resource recommendations")

            st.dataframe(
                matches_df,
                use_container_width=True,
                hide_index=True,
            )

            if "id" in matches_df.columns:
                resource_id = st.selectbox(
                    "Choose a resource location",
                    matches_df["id"].tolist(),
                    format_func=lambda value: next(
                        f"{r.get('item', 'Resource')} — {r.get('location', '')}"
                        for r in matches
                        if r["id"] == value
                    ),
                )

                resource = next(
                    r for r in matches if r["id"] == resource_id
                )

                start_lat = float(resource["latitude"])
                start_lon = float(resource["longitude"])
                end_lat = float(incident["latitude"])
                end_lon = float(incident["longitude"])

                with st.spinner("Requesting driving route..."):
                    coordinates, road_km, duration = fetch_driving_route(
                        start_lat,
                        start_lon,
                        end_lat,
                        end_lon,
                    )

                route_map = folium.Map(
                    location=[
                        (start_lat + end_lat) / 2,
                        (start_lon + end_lon) / 2,
                    ],
                    zoom_start=12,
                )

                folium.Marker(
                    [start_lat, start_lon],
                    tooltip="Resource origin",
                    popup=html.escape(str(resource.get("item", "Resource"))),
                    icon=folium.Icon(color="green"),
                ).add_to(route_map)

                folium.Marker(
                    [end_lat, end_lon],
                    tooltip="Incident destination",
                    popup=html.escape(str(incident["title"])),
                    icon=folium.Icon(color="red"),
                ).add_to(route_map)

                if coordinates:
                    folium.PolyLine(
                        coordinates,
                        color="#2563eb",
                        weight=5,
                    ).add_to(route_map)

                    a, b, c = st.columns(3)
                    a.metric("Road distance", f"{road_km} km")
                    b.metric("Estimated travel time", f"{duration} min")
                    c.metric(
                        "Recorded quantity",
                        f"{number(resource.get('quantity')):,}",
                    )

                else:
                    st.warning(
                        "Driving directions are unavailable. Check your internet "
                        "connection and verify the route independently."
                    )

                st_folium(
                    route_map,
                    use_container_width=True,
                    height=500,
                    key=f"route_{selected_id}_{resource_id}",
                )

                st.caption(
                    "The routing service may be unavailable or return incomplete "
                    "information. Verify roads and supplies before dispatch."
                )


# ==========================================================
# AUTOMATIC RESOURCE ALLOCATION
# ==========================================================

elif page == "Automatic Resource Allocation":

    show_hero(
        "RELIEF LOGISTICS INTELLIGENCE",
        "Automatic Resource Allocation",
        "Prepare a reviewable allocation suggestion for an emergency.",
    )

    if incidents.empty or resources.empty:
        st.info("Add an incident and register resources before planning allocation.")

    else:
        selected_id = st.selectbox(
            "Select incident",
            incidents["id"].tolist(),
            format_func=lambda value: next(
                f"#{r['id']} — {r['title']}"
                for _, r in incidents.iterrows()
                if r["id"] == value
            ),
        )

        incident = incidents[
            incidents["id"] == selected_id
        ].iloc[0].to_dict()

        priority = calculate_priority(incident)

        a, b, c = st.columns(3)
        a.metric("People affected", number(incident.get("people")))
        b.metric("Suggested priority", priority["ai_priority"])
        c.metric("Priority score", f"{priority['priority_score']}/100")

        st.caption(
            "This prototype uses planning assumptions, not official humanitarian "
            "standards. The plan does not reserve, dispatch, or deduct inventory."
        )

        if st.button("Generate allocation suggestions", use_container_width=True):

            try:
                from database import get_allocation_suggestions

                plan = get_allocation_suggestions(int(selected_id))

                st.session_state["allocation_plan"] = {
                    "incident_id": int(selected_id),
                    "rows": plan,
                }

            except Exception as exc:
                st.error(
                    "The allocation function is unavailable or returned an error. "
                    f"Check database.py: {exc}"
                )

        saved = st.session_state.get("allocation_plan")

        if saved and saved["incident_id"] == int(selected_id):

            plan_df = pd.DataFrame(saved["rows"])

            if plan_df.empty:
                st.warning("No matching resources were found for this incident.")

            else:
                st.markdown("## Suggested allocation plan")

                st.dataframe(
                    plan_df,
                    use_container_width=True,
                    hide_index=True,
                )

                st.download_button(
                    "Download allocation plan CSV",
                    data=plan_df.to_csv(index=False).encode("utf-8"),
                    file_name=f"reliefconnect_plan_{selected_id}.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

                st.warning(
                    "Review quantities and confirm availability with a human "
                    "coordinator. Inventory has not been changed."
                )


# ==========================================================
# RESOURCES & INVENTORY
# ==========================================================

elif page == "Resources & Inventory":

    show_hero(
        "RELIEF LOGISTICS",
        "Resources & Inventory",
        "Record relief supplies and their locations.",
    )

    resources = normalize_columns(
        load_resources(),
        ["id", "item", "quantity", "location", "latitude", "longitude"],
    )

    total_quantity = pd.to_numeric(
        resources["quantity"], errors="coerce"
    ).fillna(0).sum()

    a, b = st.columns(2)
    a.metric("Resource entries", len(resources))
    b.metric("Total recorded quantity", f"{int(total_quantity):,}")

    left, right = st.columns([1.2, 1])

    with left:
        st.markdown("### Current inventory")

        if resources.empty:
            st.info("No resources registered yet.")

        else:
            st.dataframe(
                resources,
                use_container_width=True,
                hide_index=True,
            )

            chart_data = resources.copy()
            chart_data["quantity"] = pd.to_numeric(
                chart_data["quantity"], errors="coerce"
            ).fillna(0)

            fig = px.bar(
                chart_data,
                x="item",
                y="quantity",
                color="quantity",
                labels={"item": "Resource", "quantity": "Quantity"},
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True,
            )

    with right:
        st.markdown("### Add a relief resource")

        with st.form("add_resource_form", clear_on_submit=True):

            item = st.text_input("Resource name *")
            quantity = st.number_input(
                "Quantity",
                min_value=0,
                max_value=10000000,
                value=0,
                step=1,
            )
            location = st.text_input("Storage location *")

            lat_text = st.text_input("Latitude (optional)")
            lon_text = st.text_input("Longitude (optional)")

            submitted = st.form_submit_button(
                "Add Resource",
                use_container_width=True,
            )

            if submitted:

                if not item.strip() or not location.strip():
                    st.error("Resource name and location are required.")

                elif bool(lat_text.strip()) != bool(lon_text.strip()):
                    st.error("Enter both coordinates or leave both empty.")

                elif lat_text.strip() and not valid_coordinates(lat_text, lon_text):
                    st.error("Please enter valid coordinates.")

                else:
                    lat = float(lat_text) if lat_text.strip() else None
                    lon = float(lon_text) if lon_text.strip() else None

                    try:
                        add_resource(
                            item.strip(),
                            int(quantity),
                            location.strip(),
                            lat,
                            lon,
                        )
                        st.success("Resource added successfully.")
                        st.rerun()

                    except Exception as exc:
                        st.error(f"Could not save resource: {exc}")


# ==========================================================
# VOLUNTEER HUB
# ==========================================================

elif page == "Volunteer Hub":

    show_hero(
        "COMMUNITY NETWORK",
        "Volunteer Hub",
        "Collect volunteer details for a registration preview.",
    )

    st.markdown(
        """
        <div class="section-card">
            <h3>🤝 Support your community</h3>
            <p>Enter volunteer details and preferred activities below.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("volunteer_form"):

        name = st.text_input("Full name")
        email = st.text_input("Email address")
        area = st.text_input("City / area")
        phone = st.text_input("Contact number")

        skill = st.selectbox(
            "Primary skill",
            [
                "First Aid",
                "Medical Support",
                "Food Distribution",
                "Rescue Support",
                "Transport",
                "Logistics",
                "Communication",
                "General Assistance",
            ],
        )

        availability = st.selectbox(
            "Availability",
            ["Weekdays", "Weekends", "Any time", "Emergency only"],
        )

        notes = st.text_area("Additional information")

        submitted = st.form_submit_button("Preview Registration")

        if submitted:

            if not name.strip() or not area.strip():
                st.error("Name and area are required.")

            else:
                st.success("Registration preview created.")

                st.json(
                    {
                        "Name": name,
                        "Email": email,
                        "Area": area,
                        "Phone": phone,
                        "Skill": skill,
                        "Availability": availability,
                        "Notes": notes,
                    }
                )

                st.info(
                    "This version previews volunteer details only. "
                    "Volunteer registration is not saved to the database."
                )


# ==========================================================
# AI RELIEF ASSISTANT
# ==========================================================

elif page == "AI Relief Assistant":

    show_hero(
        "SMART ASSISTANCE",
        "AI Relief Assistant",
        "Get general preparedness guidance and help using ReliefConnect.",
    )

    st.info(
        "This version uses predefined responses. It is not connected to a "
        "live AI model or official emergency databases."
    )

    if "relief_chat_history" not in st.session_state:
        st.session_state.relief_chat_history = []

    for message in st.session_state.relief_chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask about emergency preparedness, supplies, or the application..."
    )

    if prompt:

        st.session_state.relief_chat_history.append(
            {"role": "user", "content": prompt}
        )

        query = prompt.lower()

        if any(x in query for x in ["flood", "flooding"]):
            response = (
                "**Flood preparedness**\n\n"
                "- Move to higher ground if safe.\n"
                "- Avoid walking or driving through floodwater.\n"
                "- Keep essential medication, drinking water, and documents accessible.\n"
                "- Follow verified local authority instructions."
            )

        elif any(x in query for x in ["fire", "smoke", "burning"]):
            response = (
                "**Fire safety**\n\n"
                "- Leave the affected area using a safe exit.\n"
                "- Do not use elevators during a fire.\n"
                "- Do not re-enter a burning building.\n"
                "- Contact emergency services."
            )

        elif any(x in query for x in ["medical", "injury", "bleeding", "first aid"]):
            response = (
                "**Medical emergencies**\n\n"
                "- Contact emergency medical services for serious injuries.\n"
                "- For severe bleeding, apply firm direct pressure if safe.\n"
                "- Follow trained emergency dispatcher instructions."
            )

        elif any(x in query for x in ["food", "water", "supplies", "inventory"]):
            response = (
                "**Relief supply checklist**\n\n"
                "- Safe drinking water\n"
                "- Ready-to-eat food\n"
                "- First-aid supplies\n"
                "- Hygiene products\n"
                "- Blankets and shelter supplies\n\n"
                "Use Resources & Inventory to record supplies."
            )

        elif any(x in query for x in ["map", "location", "coordinates", "route"]):
            response = (
                "**Maps and routing**\n\n"
                "1. Open Emergency Map to view recorded locations.\n"
                "2. Add coordinates when reporting incidents.\n"
                "3. Register resource locations with coordinates.\n"
                "4. Open Smart Emergency Routing to review nearby resources."
            )

        elif any(x in query for x in ["report", "incident", "emergency"]):
            response = (
                "**Reporting an incident**\n\n"
                "Open Report Emergency, enter a title and location, choose "
                "severity, and submit the form. Add coordinates to map the incident.\n\n"
                "Submitting a report does not contact emergency services."
            )

        else:
            response = (
                "I can help with flood and fire preparedness, medical guidance, "
                "relief supplies, incident reporting, maps, and routing. "
                "Which topic would you like to explore?"
            )

        st.session_state.relief_chat_history.append(
            {"role": "assistant", "content": response}
        )

        st.rerun()

    if st.button("Clear conversation"):
        st.session_state.relief_chat_history = []
        st.rerun()


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;padding:12px;color:#94a3b8;font-size:12px;">
        <b style="color:#cbd5e1;">ReliefConnect</b>
        · Emergency Response Prototype
        <br>
        Educational demonstration only. Not an official emergency dispatch service.
    </div>
    """,
    unsafe_allow_html=True,
)

def fetch_driving_route(start_lat, start_lon, end_lat, end_lon):
    """
    Get a driving route from the public OSRM service.

    Returns:
        (route_coordinates, distance_km, duration_minutes)

    If routing fails, returns (None, None, None).
    """
    import requests

    try:
        url = (
            "https://router.project-osrm.org/route/v1/driving/"
            f"{float(start_lon)},{float(start_lat)};"
            f"{float(end_lon)},{float(end_lat)}"
        )

        response = requests.get(
            url,
            params={
                "overview": "full",
                "geometries": "geojson",
            },
            timeout=15,
        )
        response.raise_for_status()

        data = response.json()
        routes = data.get("routes", [])

        if not routes:
            return None, None, None

        route = routes[0]

        # OSRM gives coordinates as [longitude, latitude].
        coordinates = [
            [latitude, longitude]
            for longitude, latitude
            in route["geometry"]["coordinates"]
        ]

        distance_km = round(route["distance"] / 1000, 2)
        duration_minutes = round(route["duration"] / 60, 1)

        return coordinates, distance_km, duration_minutes

    except (
        requests.RequestException,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
    ):
        return None, None, None

