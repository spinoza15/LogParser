import io
import subprocess

import pandas as pd
import streamlit as st


def fetch_event_logs():
    """Fetch Windows System event logs via PowerShell."""
    result = subprocess.run(
        [
            "powershell",
            "-Command",
            (
                "Get-WinEvent -LogName System -MaxEvents 100"
                " | Select-Object TimeCreated, Id, LevelDisplayName, Message"
                " | ConvertTo-Csv -NoTypeInformation"
            ),
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        st.error(f"PowerShell error: {result.stderr.strip()}")
        return pd.DataFrame()
    return pd.read_csv(io.StringIO(result.stdout))


st.title("Windows Event Log Viewer")

df = fetch_event_logs()

keyword = st.text_input("Filter by keyword")

if keyword:
    mask = df.apply(
        lambda col: col.astype(str).str.contains(keyword, case=False, na=False)
    ).any(axis=1)
    df = df[mask]

st.dataframe(df, use_container_width=True)
