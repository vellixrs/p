import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

st.title("BookNest Library Dashboard-R")          # add your name here

df = pd.read_csv("loans.csv")

branch = st.sidebar.selectbox("Branch", ["All", "King Fahd", "Al Nakheel", "Al Yasmin"], index=0)
view = df if branch == "All" else df[df["branch"] == branch]

c1, c2 = st.columns(2)
c1.metric("Loans", len(view))
c2.metric("Average days", f"{view['days'].mean():.1f}")

st.subheader("Loans by genre")
counts = view["genre"].value_counts().reset_index()
counts.columns = ["genre", "loans"]
fig, ax = plt.subplots()
sns.barplot(data=counts, x="loans", y="genre", ax=ax)
st.pyplot(fig)
