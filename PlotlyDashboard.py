
import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# Read student records
df = pd.read_json("students.json")

# Create dashboard layout
fig = make_subplots(
    rows=3,
    cols=2,
    subplot_titles=(
        "Student-wise Study Hours",
        "Study Hours Distribution",
        "Study Hours Histogram",
        "Total vs Average Hours",
        "Study Hours Box Plot"
    ),
    specs=[
        [{"type": "xy"}, {"type": "domain"}],
        [{"type": "xy"}, {"type": "xy"}],
        [{"type": "xy"}, None]
    ]
)

# 1. Bar Chart
fig.add_trace(
    go.Bar(
        x=df["name"],
        y=df["total_hours"],
        name="Total Hours",
        marker_color="royalblue"
    ),
    row=1, col=1
)

# 2. Pie Chart
fig.add_trace(
    go.Pie(
        labels=df["name"],
        values=df["total_hours"],
        name="Study Distribution"
    ),
    row=1, col=2
)

# 3. Histogram
fig.add_trace(
    go.Histogram(
        x=df["total_hours"],
        name="Study Hours",
        marker_color="mediumseagreen"
    ),
    row=2, col=1
)

# 4. Scatter Plot
fig.add_trace(
    go.Scatter(
        x=df["total_hours"],
        y=df["average_hours"],
        mode="markers",
        text=df["name"],
        name="Student Comparison",
        marker=dict(size=12, color="orange")
    ),
    row=2, col=2
)

# 5. Box Plot
fig.add_trace(
    go.Box(
        y=df["total_hours"],
        name="Study Hours",
        marker_color="purple"
    ),
    row=3, col=1
)

# Dashboard title and layout
fig.update_layout(
    title_text="StudentDashBoard - Interactive Data Visualization",
    height=1000,
    showlegend=True
)

fig.show()
