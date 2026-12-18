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
    "Huruf F": [
        [0, 0.5, 0.5, 1.5, 1.5, 0.5, 0.5, 2, 2, 0, 0],
        [0, 0, 1.2, 1.2, 1.7, 1.7, 2.5, 2.5, 3, 3, 0]
    ],
    "Segitiga": [[0, 2, 0, 0], [0, 0, 2, 0]],
    "Persegi": [[0, 2, 2, 0, 0], [0, 0, 2, 2, 0]],
}

# ==========================================
# ANTARMUKA STREAMLIT - GLASSMORPHISM THEME
# ==========================================
st.set_page_config(page_title="Simulator Transformasi Geometri 2D", layout="wide")

# Custom CSS untuk Glassmorphism, Soft Blush-Pink & Rose-Gold
st.markdown("""
    <style>
    /* Background Gradient Soft Blush Pink & Warm Rose */
    .stApp {
        background: linear-gradient(135deg, #FFF0F5 0%, #FFE4E1 50%, #FFD1DC 100%);
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.55) !important;
        backdrop-filter: blur(12px) !important;
        border-right: 1px solid rgba(212, 143, 143, 0.3) !important;
    }
    
    /* Frosted Glass Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.5) !important;
        backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(212, 143, 143, 0.25) !important;
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 8px 32px 0 rgba(199, 116, 128, 0.1) !important;
        margin-bottom: 20px !important;
    }
    
    /* Header Styling */
    h1 {
        color: #8B4A53 !important;
        font-family: 'Helvetica Neue', Arial, sans-serif !important;
        font-weight: 700 !important;
    }
    h2, h3, h4 {
        color: #9C525E !important;
        font-family: 'Helvetica Neue', Arial, sans-serif !important;
    }
    
    /* Rose gold button & sliders */
    div.stButton > button {
        background: linear-gradient(135deg, #E8A7A1 0%, #D48F8F 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(212, 143, 143, 0.3) !important;
        transition: all 0.3s ease !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(212, 143, 143, 0.45) !important;
    }
    
    /* Tabs customization */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: rgba(255, 255, 255, 0.3);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(212, 143, 143, 0.2);
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 8px;
        color: #8B4A53;
        font-weight: 500;
        background-color: transparent;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(255, 255, 255, 0.8) !important;
        color: #9C525E !important;
        box-shadow: 0 4px 12px rgba(199, 116, 128, 0.15) !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header Utama
st.markdown("""
<div style="padding: 10px 0px;">
    <h1>📐 Simulator Transformasi Geometri 2D</h1>
    <p style="color: #9C525E; font-size: 1.1rem; margin-top: -5px;">
        Proyek Akhir Aljabar Matriks — Implementasi Algoritma Inti Manual (Proyek 5)
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar Input
st.sidebar.markdown("<h3 style='color: #8B4A53;'>1. Pilih Bangun Datar</h3>", unsafe_allow_html=True)
pilihan_bangun = list(BANGUN.keys()) + ["Input Titik Kustom"]
nama_bangun = st.sidebar.selectbox("Objek 2D:", pilihan_bangun)

if nama_bangun == "Input Titik Kustom":
    st.sidebar.caption("Pisahkan angka dengan koma (contoh: 0, 2, 1, 0)")
    teks_x = st.sidebar.text_input("Koordinat X:", "0, 2, 1, 0")
    teks_y = st.sidebar.text_input("Koordinat Y:", "0, 0, 2, 0")
    try:
        xs = [float(i.strip()) for i in teks_x.split(",") if i.strip()]
        ys = [float(i.strip()) for i in teks_y.split(",") if i.strip()]
        if len(xs) == len(ys) and len(xs) >= 2:
            P = [xs, ys]
        else:
            st.sidebar.error("Jumlah X dan Y harus sama (minimal 2 titik).")
            P = BANGUN["Segitiga"]
    except ValueError:
        st.sidebar.error("Masukkan angka yang valid.")
        P = BANGUN["Segitiga"]
else:
    P = BANGUN[nama_bangun]

st.sidebar.markdown("<h3 style='color: #8B4A53;'>2. Pilih Transformasi</h3>", unsafe_allow_html=True)
jenis = st.sidebar.selectbox(
    "Jenis Transformasi:",
    [
        "Identitas (Reset)",
        "Scaling",
        "Rotasi",
        "Refleksi (Sumbu X)",
        "Shear Horizontal",
        "Proyeksi / Kolaps (det = 0)",
        "Matriks Kustom 2x2"
    ]
)

if jenis == "Identitas (Reset)":
    A = [[1.0, 0.0], [0.0, 1.0]]
elif jenis == "Scaling":
    sx = st.sidebar.slider("Skala X (sx)", -3.0, 3.0, 1.5, 0.1)
    sy = st.sidebar.slider("Skala Y (sy)", -3.0, 3.0, 1.0, 0.1)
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
elif jenis == "Proyeksi / Kolaps (det = 0)":
    A = [[1.0, 0.0], [0.0, 0.0]]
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

def plot_bangun_styled(ax, coords, judul, warna_garis, warna_fill, A_basis=None):
    # Styling plot matching blush-pink & rose-gold aesthetic
    ax.set_facecolor('#FFFBFB')
    ax.plot(coords[0], coords[1], color=warna_garis, linewidth=2.8, marker='o', markersize=5, markerfacecolor=warna_garis, markeredgecolor='white', markeredgewidth=1.5)
    ax.fill(coords[0], coords[1], color=warna_fill, alpha=0.35)
    
    if A_basis is not None:
        ax.arrow(0, 0, A_basis[0][0], A_basis[1][0], head_width=0.15, color='#E05A6D', length_includes_head=True, label='Ae1 / e1', zorder=5, linewidth=2)
        ax.arrow(0, 0, A_basis[0][1], A_basis[1][1], head_width=0.15, color='#4A7C59', length_includes_head=True, label='Ae2 / e2', zorder=5, linewidth=2)
        ax.legend(loc='upper right', facecolor='white', edgecolor='#D48F8F', framealpha=0.9)
        
    ax.axhline(0, color='#9C525E', linewidth=1.0, alpha=0.6)
    ax.axvline(0, color='#9C525E', linewidth=1.0, alpha=0.6)
    ax.grid(True, linestyle='--', color='#E8D3D6', alpha=0.7)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal')
    ax.set_title(judul, color='#8B4A53', fontsize=12, fontweight='bold')
    ax.tick_params(colors='#8B4A53', labelsize=9)
    for spine in ax.spines.values():
        spine.set_color('#D48F8F')
        spine.set_linewidth(1.2)

with col1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    fig1, ax1 = plt.subplots(figsize=(5, 4.5))
    plot_bangun_styled(ax1, P, "Sebelum Transformasi (P)", "#3B5998", "#8FA9E6", [[1, 0], [0, 1]])
    st.pyplot(fig1)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    fig2, ax2 = plt.subplots(figsize=(5, 4.5))
    plot_bangun_styled(ax2, P_hasil, "Sesudah Transformasi (A · P)", "#D46A78", "#F5B7B1", A)
    st.pyplot(fig2)
    st.markdown("</div>", unsafe_allow_html=True)

# Panel Informasi & Modul Eksplorasi 7 Materi
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Matriks & Determinan",
    "🪜 OBE & Rank",
    "🔍 SPL (Transformasi Balik)",
    "🎯 Nilai & Vektor Eigen"
])

with tab1:
    st.markdown("<h4 style='color: #8B4A53;'>Matriks Transformasi A & Determinan</h4>", unsafe_allow_html=True)
    c_m1, c_m2 = st.columns([1, 2])
    with c_m1:
        st.write("Matriks Transformasi $A$:")
        st.write(np.round(A, 3))
    with c_m2:
        st.write(f"**Determinan manual:** `det(A) = {det_A:.3f}`")
        if abs(det_A) < 1e-9:
            st.error("Singular (`det = 0`): Bangun kolaps ke garis atau titik!")
        elif det_A < 0:
            st.warning(f"Orientasi terbalik (cermin)! Faktor skala luas = `{abs(det_A):.3f}x`")
        else:
            st.success(f"Orientasi tetap. Faktor skala luas = `{abs(det_A):.3f}x`")

    st.write("**Matriks Koordinat Awal (P) & Transpose (Pᵀ):**")
    c_p, c_pt = st.columns(2)
    with c_p:
        st.caption("Matriks P (2 × n)")
        st.write(np.round(P, 2))
    with c_pt:
        st.caption("Transpose Pᵀ (n × 2)")
        st.write(np.round(transpose_manual(P), 2))

with tab2:
    st.markdown("<h4 style='color: #8B4A53;'>Operasi Baris Elementer (OBE) pada Matriks A</h4>", unsafe_allow_html=True)
    _, langkah, rank = obe_2x2_manual(A)
    for step in langkah:
        st.markdown(f"- {step}")
    st.info(f"**Rank matriks A = {rank}**")

with tab3:
    st.markdown("<h4 style='color: #8B4A53;'>SPL: Transformasi Balik ($A \\cdot x = b$)</h4>", unsafe_allow_html=True)
    c_b1, c_b2 = st.columns(2)
    with c_b1:
        b1 = st.number_input("Koordinat hasil x (b1):", value=2.0)
    with c_b2:
        b2 = st.number_input("Koordinat hasil y (b2):", value=1.0)
    if abs(det_A) >= 1e-9:
        x1 = (b1 * A[1][1] - A[0][1] * b2) / det_A
        x2 = (A[0][0] * b2 - b1 * A[1][0]) / det_A
        st.success(f"Solusi tunggal ditemukan! Titik asal $x = ({x1:.3f}, {x2:.3f})$")
    else:
        st.warning("Matriks singular (`det = 0`), SPL tidak memiliki solusi tunggal (bisa tak hingga atau tidak ada solusi).")

with tab4:
    st.markdown("<h4 style='color: #8B4A53;'>Nilai Eigen & Vektor Eigen ($A \\cdot v = \\lambda \\cdot v$)</h4>", unsafe_allow_html=True)
    vals, vecs = np.linalg.eig(np.array(A))
    
    col_eig1, col_eig2 = st.columns([1, 1])
    with col_eig1:
        for i in range(len(vals)):
            v = vecs[:, i]
            lam = vals[i]
            if np.iscomplexobj(lam) and abs(lam.imag) > 1e-9:
                st.write(f"**λ{i+1} = `{lam:.3f}`** (Bilangan kompleks — tidak ada arah garis real yang tetap, contohnya pada rotasi).")
            else:
                v_r = v.real
                lam_r = lam.real
                Av = np.array(A) @ v_r
                lam_v = lam_r * v_r
                st.write(f"**λ{i+1} = `{lam_r:.3f}`**, v{i+1} = `{np.round(v_r, 3)}`")
                st.caption(f"Verifikasi: A·v = `{np.round(Av, 3)}` ≈ λ·v = `{np.round(lam_v, 3)}`")
    
    with col_eig2:
        fig_e, ax_e = plt.subplots(figsize=(3.8, 3.8))
        ax_e.set_facecolor('#FFFBFB')
        for i in range(len(vals)):
            if not (np.iscomplexobj(vals[i]) and abs(vals[i].imag) > 1e-9):
                v_r = vecs[:, i].real
                Av = np.array(A) @ v_r
                ax_e.arrow(0, 0, v_r[0], v_r[1], head_width=0.1, color='#3B5998', length_includes_head=True, label=f'v{i+1}', linewidth=1.8)
                ax_e.arrow(0, 0, Av[0], Av[1], head_width=0.1, color='#D46A78', linestyle='--', length_includes_head=True, label=f'A·v{i+1}', linewidth=1.8)
        ax_e.axhline(0, color='#9C525E', linewidth=0.8, alpha=0.6)
        ax_e.axvline(0, color='#9C525E', linewidth=0.8, alpha=0.6)
        ax_e.grid(True, linestyle='--', color='#E8D3D6', alpha=0.7)
        ax_e.set_xlim(-3, 3)
        ax_e.set_ylim(-3, 3)
        ax_e.set_aspect('equal')
        ax_e.set_title("Plot Vektor Eigen (v vs A·v)", color='#8B4A53', fontsize=10, fontweight='bold')
        ax_e.legend(loc='upper right', fontsize='small', facecolor='white', edgecolor='#D48F8F')
        for spine in ax_e.spines.values():
            spine.set_color('#D48F8F')
        st.pyplot(fig_e)

st.markdown("</div>", unsafe_allow_html=True)
