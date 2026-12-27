import streamlit as st
from upload import pick_file
from loader import load_log, search_ip, unique_values
from detector import failed_by_ip, find_attackers, possible_breaches

st.set_page_config(page_title="LogGuard", page_icon="🛡️", layout="wide")
st.title("🛡️ LogGuard")
st.write("Is someone trying to break into our accounts? LogGuard reads the login log and tells you.")

events, bad_count = load_log(pick_file("Upload a login log", "data/auth_log.txt"))
limit = st.sidebar.slider("Failed logins that count as an attack", 2, 10, 5)
attackers = find_attackers(events, limit)
breaches = possible_breaches(events, limit)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Login attempts", len(events))
c2.metric("Different IPs", len(unique_values(events, "ip")))
c3.metric("Attacking IPs", len(attackers))
c4.metric("Damaged lines", bad_count)

for ip, user in breaches:
    st.error(f"URGENT: account '{user}' may be hacked (from {ip}). Reset its password.")
for ip, failures in attackers:
    st.warning(f"{ip} failed to log in {failures} times. Consider blocking it.")
if not attackers:
    st.success("No password-guessing attacks found.")

st.subheader("Failed logins per IP address")
failed = failed_by_ip(events)
if failed:
    st.bar_chart({"IP": list(failed.keys()), "Failed logins": list(failed.values())},
                 x="IP", y="Failed logins")

st.subheader("Investigate an IP address")
if events:
    ip = st.selectbox("IP address", list(unique_values(events, "ip")))
    st.dataframe(search_ip(events, ip))
