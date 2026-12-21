
import streamlit as st
from collections import Counter

st.set_page_config(
    page_title="Python Log Analyser",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Python Log Analyser")
st.subheader("Cybersecurity Monitoring Dashboard")

# Read the log file
log_file = "logs/sample.log"

try:
    with open(log_file, "r") as file:
        logs = file.readlines()

    # Count failed login attempts
    failed_logins = [
        line for line in logs
        if "failed login" in line.lower()
    ]

    # Count unauthorized access events
    unauthorized = [
        line for line in logs
        if "unauthorized" in line.lower()
    ]

    # Extract IP addresses from failed login records
    suspicious_ips = []

    for line in failed_logins:
        for word in line.split():
            if word.count(".") == 3:
                suspicious_ips.append(word)

    ip_counts = Counter(suspicious_ips)

    # Dashboard metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Log Entries", len(logs))
    col2.metric("Failed Login Attempts", len(failed_logins))
    col3.metric("Security Alerts", len(failed_logins) + len(unauthorized))

    st.subheader("Security Overview")

    if failed_logins:
        st.warning(f"{len(failed_logins)} failed login attempts detected.")
    else:
        st.success("No failed login attempts detected.")

    if unauthorized:
        st.error(f"{len(unauthorized)} unauthorized access events detected.")

    st.subheader("Suspicious IP Address Analysis")

    if ip_counts:
        ip_data = {
            "IP Address": list(ip_counts.keys()),
            "Failed Login Attempts": list(ip_counts.values())
        }

        st.table(ip_data)

        for ip, count in ip_counts.items():
            if count >= 3:
                st.error(
                    f"Possible brute-force attack detected from {ip}"
                )
            else:
                st.warning(
                    f"Suspicious login activity from {ip}"
                )

    else:
        st.success("No suspicious IP addresses found.")

    st.subheader("Log File Contents")
    st.text("".join(logs))

except FileNotFoundError:
    st.error("Log file not found. Please check logs/sample.log")