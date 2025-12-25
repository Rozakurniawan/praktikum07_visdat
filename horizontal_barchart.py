import streamlit as st 
import matplotlib.pyplot as plt
import numpy as np

# Judul
st.title("Praktikum 7 - Visualisasi Data")
st.subheader("Horizontal Bar Chart & Stacked Horizontal Bar Chart")

# Identitas Kelompok
st.write("Kelompok: 13")
st.markdown("""
- ROZA KURNIAWAN NUR WAKID (0110222124)
- PRAMANA RAHMANSAH PUTRA (0110122051)
- IMAD HASAN AQIL (0110221166)
""")

# Dataset
brand = ['Brand A', 'Brand B', 'Brand C', 'Brand D']
sales_2023 = [350, 420, 300, 500]
sales_2024 = [400, 450, 350, 550]

# Atur posisi y
y = np.arange(len(brand))
bar_width = 0.4

# Filter kategori
kategori = st.selectbox("Pilih Kategori Visualisasi:", 
                        ["Basic Chart", "Kustomisasi Grafik", "Multiple Chart"]
)

# Basic bar chart
if kategori == "Basic Chart":
    st.subheader("Horizontal Bar Chart")
    fig1, ax1 = plt.subplots()

    #grafik batang horizontal
    ax1.set_yticks(y)
    ax1.set_yticklabels(brand)
    ax1.set_title('Horizontal Bar Chart')
    ax1.set_xlabel('Jumlah Penjualan')
    ax1.set_ylabel('Merek')
    ax1.barh(y, sales_2023, color='skyblue')
    st.pyplot(fig1)

    # Stacked horizontal bar chart
    st.subheader("Stacked Horizontal Bar Chart")
    fig2, ax2 = plt.subplots()
    ax2.set_yticks(y)
    ax2.set_yticklabels(brand)
    ax2.set_title('Stacked Horizontal Bar Chart')
    ax2.set_xlabel('Jumlah Penjualan')
    ax2.set_ylabel('Merek')
    ax2.barh(y, sales_2023, color='skyblue', label='2023')
    ax2.barh(y, sales_2024, color='lightcoral', label='2024', left=sales_2023)
    ax2.legend()
    st.pyplot(fig2)

# Kustomisasi grafik
elif kategori == "Kustomisasi Grafik":
    st.subheader("Kustomisasi Horizontal Bar Chart")
    fig3, ax3 = plt.subplots()
    ax3.set_yticks(y)
    ax3.set_yticklabels(brand)
    ax3.set_title('Kustomisasi Horizontal Bar Chart')
    ax3.set_xlabel('Jumlah Penjualan')
    ax3.set_ylabel('Merek')
    ax3.barh(y, sales_2023, color='skyblue', edgecolor='black')
    ax3.grid(axis='x', linestyle='--', alpha=0.7)

    # Label nilai
    for i, v in enumerate(sales_2023):
        ax3.text(v + 5, i, str(v), color='black', va='center')

    st.pyplot(fig3)

    # Stacked horizontal bar chart dengan kustomisasi
    st.subheader("Kustomisasi Stacked Horizontal Bar Chart")
    fig4, ax4 = plt.subplots()
    ax4.set_yticks(y)
    ax4.set_yticklabels(brand)
    ax4.set_title('Kustomisasi Stacked Horizontal Bar Chart')
    ax4.set_xlabel('Jumlah Penjualan')
    ax4.set_ylabel('Merek')
    ax4.barh(y, sales_2023, color='skyblue', label='2023')
    ax4.barh(y, sales_2024, left=sales_2023, color='lightcoral', label='2024', edgecolor='black')
    ax4.grid(axis='x', linestyle='--', alpha=0.7)
    st.pyplot(fig4)

# Multiple chart
else:
    st.subheader("Multiple Horizontal Bar Chart")
    fig5, ax5 = plt.subplots()
    ax5.set_yticks(y)
    ax5.set_yticklabels(brand)
    ax5.set_title('Multiple Horizontal Bar Chart')
    ax5.set_xlabel('Jumlah Penjualan')
    ax5.set_ylabel('Merek')
    ax5.barh(y - bar_width/2, sales_2023, height=bar_width, color='skyblue', label='2023')
    ax5.barh(y + bar_width/2, sales_2024, height=bar_width, color='lightcoral', label='2024')
    ax5.grid(axis='x', linestyle='--', alpha=0.6)
    ax5.legend()
    st.pyplot(fig5)

    # Multiple stacked horizontal bar chart
    st.subheader("Multiple Stacked Horizontal Bar Chart")
    fig6, ax6 = plt.subplots()
    ax6.set_yticks(y)
    ax6.set_yticklabels(brand)
    ax6.set_title('Multiple Stacked Horizontal Bar Chart')
    ax6.set_xlabel('Jumlah Penjualan')
    ax6.set_ylabel('Merek')
    ax6.barh(y - bar_width/2, sales_2023, height=bar_width, color='skyblue', label='2023')
    ax6.barh(y - bar_width/2, sales_2024, left=sales_2023, height=bar_width, color='lightcoral', label='2024')
    ax6.legend()
    st.pyplot(fig6)