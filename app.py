import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# ALGORITMA INTI MANUAL (TANPA SOLVER INSTAN)
# ==========================================

def kali_matriks_manual(A, B):
    """Perkalian matriks 2D dari nol."""
    baris_A = len(A)
    kolom_A = len(A[0])
    kolom_B = len(B[0])
    hasil = [[0.0 for _ in range(kolom_B)] for _ in range(baris_A)]
    for i in range(baris_A):
        for j in range(kolom_B):
            total = 0.0
            for k in range(kolom_A):
                total += A[i][k] * B[k][j]
            hasil[i][j] = total
    return hasil

def determinan_2x2_manual(A):
    """Menghitung determinan matriks 2x2 secara manual."""
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]

def obe_2x2_manual(A):
    """Menampilkan langkah OBE (Eliminasi Gauss) pada matriks 2x2 untuk mencari rank."""
    M = [[float(A[0][0]), float(A[0][1])], [float(A[1][0]), float(A[1][1])]]
    langkah = [f"Matriks awal:\n`{np.round(M, 3).tolist()}`"]
    
    # Pertukaran baris jika pivot nol
    if abs(M[0][0]) < 1e-9 and abs(M[1][0]) >= 1e-9:
        M[0], M[1] = M[1], M[0]
        langkah.append(f"Tukar B1 ↔ B2:\n`{np.round(M, 3).tolist()}`")
        
    # Jadikan pivot pertama bernilai 1
    if abs(M[0][0]) >= 1e-9:
        p1 = M[0][0]
        M[0] = [M[0][0]/p1, M[0][1]/p1]
        langkah.append(f"B1 = B1 / {p1:.2f}:\n`{np.round(M, 3).tolist()}`")
        
        # Nolkan elemen di bawah pivot
        faktor = M[1][0]
        if abs(faktor) >= 1e-9:
            M[1] = [M[1][0] - faktor*M[0][0], M[1][1] - faktor*M[0][1]]
            langkah.append(f"B2 = B2 - ({faktor:.2f})·B1:\n`{np.round(M, 3).tolist()}`")
            
    # Cek rank
    rank = 0
    for baris in M:
        if any(abs(x) >= 1e-9 for x in baris):
            rank += 1
    return M, langkah, rank

def transpose_manual(P):
    """Transpose matriks dari nol."""
    return [[P[j][i] for j in range(len(P))] for i in range(len(P[0]))]

# ==========================================
# DATA BANGUN DATAR (MATRIKS 2 x n)
# ==========================================
BANGUN = {
    "Segitiga": [[0, 2, 0, 0], [0, 0, 2, 0]],
    "Persegi": [[0, 2, 2, 0, 0], [0, 0, 2, 2, 0]],
    "Huruf F": [
        [0, 0.5, 0.5, 1.5, 1.5, 0.5, 0.5, 2, 2, 0, 0],
        [0, 0, 1.2, 1.2, 1.7, 1.7, 2.5, 2.5, 3, 3, 0]
    ]
}

# ==========================================
# ANTARMUKA STREAMLIT
# ==========================================
st.set_page_config(page_title="Simulator Transformasi Geometri 2D", layout="wide")
st.title("📐 Simulator Transformasi Geometri 2D")
st.caption("Proyek Akhir Aljabar Matriks — Implementasi Algoritma Inti Manual (Proyek 5)")

# Sidebar Input
st.sidebar.header("1. Pilih Bangun Datar")
nama_bangun = st.sidebar.selectbox("Objek 2D:", list(BANGUN.keys()))
P = BANGUN[nama_bangun]

st.sidebar.header("2. Pilih Transformasi")
jenis = st.sidebar.selectbox(
    "Jenis Transformasi:",
    ["Identitas (Reset)", "Scaling", "Rotasi", "Refleksi (Sumbu X)", "Shear Horizontal", "Matriks Kustom 2x2"]
)

if jenis == "Identitas (Reset)":
    A = [[1.0, 0.0], [0.0, 1.0]]
elif jenis == "Scaling":
    sx = st.sidebar.slider("Skala X (sx)", -3.0, 3.0, 2.0, 0.1)
    sy = st.sidebar.slider("Skala Y (sy)", -3.0, 3.0, 1.5, 0.1)
    A = [[sx, 0.0], [0.0, sy]]
elif jenis == "Rotasi":
    sudut = st.sidebar.slider("Sudut (derajat)", -180, 180, 45, 5)
    rad = np.radians(sudut)
    A = [[np.cos(rad), -np.sin(rad)], [np.sin(rad), np.cos(rad)]]
elif jenis == "Refleksi (Sumbu X)":
    A = [[1.0, 0.0], [0.0, -1.0]]
elif jenis == "Shear Horizontal":
    k = st.sidebar.slider("Faktor Shear (k)", -3.0, 3.0, 1.0, 0.1)
    A = [[1.0, k], [0.0, 1.0]]
else:
    c1, c2 = st.sidebar.columns(2)
    a11 = c1.number_input("a11", value=1.0)
    a12 = c2.number_input("a12", value=2.0)
    a21 = c1.number_input("a21", value=0.0)
    a22 = c2.number_input("a22", value=1.0)
    A = [[a11, a12], [a21, a22]]

# Perhitungan Inti
P_hasil = kali_matriks_manual(A, P)
det_A = determinan_2x2_manual(A)

# Visualisasi Berdampingan
col1, col2 = st.columns(2)

def plot_bangun(ax, coords, judul, warna, A_basis=None):
    ax.plot(coords[0], coords[1], color=warna, linewidth=2.5, marker='o', markersize=4)
    ax.fill(coords[0], coords[1], color=warna, alpha=0.2)
    # Vektor basis e1, e2 atau hasil transformasinya
    if A_basis is not None:
        ax.arrow(0, 0, A_basis[0][0], A_basis[1][0], head_width=0.15, color='red', label='Ae1 / e1')
        ax.arrow(0, 0, A_basis[0][1], A_basis[1][1], head_width=0.15, color='green', label='Ae2 / e2')
        ax.legend(loc='upper right')
    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal')
    ax.set_title(judul)

with col1:
    fig1, ax1 = plt.subplots()
    plot_bangun(ax1, P, "Sebelum Transformasi (P)", "blue", [[1, 0], [0, 1]])
    st.pyplot(fig1)

with col2:
    fig2, ax2 = plt.subplots()
    plot_bangun(ax2, P_hasil, "Sesudah Transformasi (A · P)", "orange", A)
    st.pyplot(fig2)

# Panel Informasi & Modul Eksplorasi 7 Materi
st.divider()
tab1, tab2, tab3, tab4 = st.tabs(["📊 Matriks & Determinan", "🪜 OBE & Rank", "🔍 SPL (Transformasi Balik)", "🎯 Nilai & Vektor Eigen"])

with tab1:
    st.subheader("Matriks Transformasi A & Determinan")
    st.write("Matriks Transformasi $A$:")
    st.write(np.round(A, 3))
    st.write(f"**Determinan manual:** `det(A) = {det_A:.3f}`")
    if abs(det_A) < 1e-9:
        st.error("Singular (`det = 0`): Bangun kolaps ke garis atau titik!")
    elif det_A < 0:
        st.warning(f"Orientasi terbalik (cermin)! Faktor skala luas = `{abs(det_A):.3f}x`")
    else:
        st.success(f"Orientasi tetap. Faktor skala luas = `{abs(det_A):.3f}x`")

with tab2:
    st.subheader("Operasi Baris Elementer (OBE) pada Matriks A")
    _, langkah, rank = obe_2x2_manual(A)
    for step in langkah:
        st.markdown(f"- {step}")
    st.info(f"**Rank matriks A = {rank}**")

with tab3:
    st.subheader("SPL: Transformasi Balik ($A \\cdot x = b$)")
    b1 = st.number_input("Koordinat hasil x (b1):", value=2.0)
    b2 = st.number_input("Koordinat hasil y (b2):", value=1.0)
    if abs(det_A) >= 1e-9:
        x1 = (b1 * A[1][1] - A[0][1] * b2) / det_A
        x2 = (A[0][0] * b2 - b1 * A[1][0]) / det_A
        st.success(f"Solusi tunggal ditemukan! Titik asal $x = ({x1:.3f}, {x2:.3f})$")
    else:
        st.warning("Matriks singular (`det = 0`), SPL tidak memiliki solusi tunggal (bisa tak hingga atau tidak ada solusi).")

with tab4:
    st.subheader("Nilai Eigen & Vektor Eigen ($A \\cdot v = \\lambda \\cdot v$)")
    vals, vecs = np.linalg.eig(np.array(A))
    for i in range(len(vals)):
        v = vecs[:, i]
        lam = vals[i]
        Av = np.array(A) @ v
        lam_v = lam * v
        st.write(f"**λ{i+1} = `{lam:.3f}`**, v{i+1} = `{np.round(v, 3)}`")
        st.caption(f"Verifikasi: A·v = `{np.round(Av, 3)}` ≈ λ·v = `{np.round(lam_v, 3)}`")