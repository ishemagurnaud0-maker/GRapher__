⚡ Charge & Current Calculator

This project is a Python-based calculator and visualizer for charge and current variation in simple harmonic motion (SHM), commonly used in AC circuit and oscillation physics.

It computes the charge and current as functions of time and displays their graphs using NumPy and Matplotlib.

📌 Features

Accepts maximum charge (Qo) in microcoulombs (µC)

Accepts angular frequency in the form 
𝑛
×
𝜋
n×π rad/s

Automatically:

Converts units correctly

Calculates the period (T)

Computes charge Q(t) and current I(t)

Displays:

Numerical results in the terminal

Graphs of Charge vs Time

Graphs of Current vs Time

🧮 Physics Background

The program is based on the equations:

𝑄
(
𝑡
)
=
𝑄
0
sin
⁡
(
𝜔
𝑡
)
Q(t)=Q
0
	​

sin(ωt)
𝐼
(
𝑡
)
=
𝑑
𝑄
𝑑
𝑡
=
𝑄
0
𝜔
cos
⁡
(
𝜔
𝑡
)
I(t)=
dt
dQ
	​

=Q
0
	​

ωcos(ωt)

Where:

𝑄
0
Q
0
	​

 is the maximum charge

𝜔
ω is the angular frequency

𝑡
t is time

𝐼
(
𝑡
)
I(t) is the current

🛠️ Requirements

Make sure you have Python installed, then install the required libraries:

pip install numpy matplotlib

▶️ How to Run

Save the script as charge_current_calculator.py

Open a terminal in the project folder

Run:

python charge_current_calculator.py


Enter:

Maximum charge 
𝑄
0
Q
0
	​

 (in µC)

Value of 
𝑛
n where 
𝜔
=
𝑛
𝜋
ω=nπ

📊 Output
Terminal Output

Period in seconds and milliseconds

Maximum charge

Maximum current in amperes and milliamperes

Graphs

Charge vs Time

Current vs Time

Both graphs include labels, titles, and gridlines for clarity.

📚 Educational Use

This project is ideal for:

Physics students studying AC circuits

Understanding the relationship between charge and currents

Visualizing phase difference between charge and current

👨‍💻 Author

Ishema Gurnaud
