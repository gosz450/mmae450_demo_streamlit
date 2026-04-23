import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="1D Heat Equation FTCS Demo", layout="wide")


def solve_heat_ftcs(
    L=1.0,
    alpha=0.10,
    nx=51,
    t_final=0.20,
    lam=0.40,
    T_left=0.0,
    T_right=0.0,
    ic_type="hot_bump"
):
    dx = L / (nx - 1)
    dt = lam * dx**2 / alpha
    nt = int(np.ceil(t_final / dt)) + 1

    x = np.linspace(0.0, L, nx)
    t = np.linspace(0.0, dt * (nt - 1), nt)

    T = np.zeros(nx)

    if ic_type == "hot_bump":
        T[(x >= 0.4 * L) & (x <= 0.6 * L)] = 1.0
    elif ic_type == "sine":
        T = np.sin(np.pi * x / L)
    elif ic_type == "linear":
        T = 1.0 - x / L
    else:
        raise ValueError("Unknown ic_type")

    T[0] = T_left
    T[-1] = T_right

    T_hist = np.zeros((nt, nx))
    T_hist[0, :] = T.copy()

    for n in range(nt - 1):
        T_new = T.copy()
        for i in range(1, nx - 1):
            T_new[i] = T[i] + lam * (T[i + 1] - 2.0 * T[i] + T[i - 1])

        T_new[0] = T_left
        T_new[-1] = T_right

        T = T_new
        T_hist[n + 1, :] = T.copy()

    return x, t, T_hist, dt, dx


st.title("1D Heat Equation: FTCS Demo")
st.write("We solve the one-dimensional transient heat equation")
st.latex(r"\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}")

st.write("using the FTCS method with")
st.latex(r"\lambda = \frac{\alpha \Delta t}{\Delta x^2}")

st.write("The FTCS update equation is")
st.latex(r"T_i^{n+1} = T_i^n + \lambda \left(T_{i+1}^n - 2T_i^n + T_{i-1}^n\right)")

with st.sidebar:
    st.header("Model inputs")
    L = st.slider("Rod length L", 0.5, 5.0, 1.0, 0.1)
    alpha = st.slider("Thermal diffusivity alpha", 0.01, 1.00, 0.10, 0.01)
    nx = st.slider("Number of grid points", 11, 201, 51, 10)
    t_final = st.slider("Final time", 0.02, 1.00, 0.20, 0.02)
    lam = st.slider("Lambda", 0.05, 0.90, 0.40, 0.01)
    T_left = st.slider("Left boundary temperature", -1.0, 1.0, 0.0, 0.1)
    T_right = st.slider("Right boundary temperature", -1.0, 1.0, 0.0, 0.1)
    ic_type = st.selectbox("Initial condition", ["hot_bump", "sine", "linear"])

x, t, T_hist, dt, dx = solve_heat_ftcs(
    L=L,
    alpha=alpha,
    nx=nx,
    t_final=t_final,
    lam=lam,
    T_left=T_left,
    T_right=T_right,
    ic_type=ic_type,
)

if lam <= 0.5:
    st.success(f"Stable choice: lambda = {lam:.3f} <= 0.5")
else:
    st.warning(f"Warning: lambda = {lam:.3f} > 0.5, so FTCS may be unstable")

col1, col2, col3 = st.columns(3)
col1.metric("dx", f"{dx:.5f}")
col2.metric("dt", f"{dt:.6f}")
col3.metric("time levels", f"{len(t)}")

fig1, ax1 = plt.subplots(figsize=(7, 4))
snapshot_indices = [0, len(t) // 4, len(t) // 2, 3 * len(t) // 4, len(t) - 1]
for k in snapshot_indices:
    ax1.plot(x, T_hist[k, :], label=f"t = {t[k]:.3f}")
ax1.set_xlabel("x")
ax1.set_ylabel("Temperature")
ax1.set_title("FTCS solution snapshots")
ax1.grid(True)
ax1.legend()
st.pyplot(fig1)

fig2, ax2 = plt.subplots(figsize=(7, 4))
im = ax2.imshow(
    T_hist,
    aspect="auto",
    origin="lower",
    extent=[x[0], x[-1], t[0], t[-1]],
)
ax2.set_xlabel("x")
ax2.set_ylabel("t")
ax2.set_title("Space-time temperature field")
fig2.colorbar(im, ax=ax2, label="Temperature")
st.pyplot(fig2)
