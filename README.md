# Stochastic SIR Epidemic Model

### Project overview
This project implements a stochastic SIR (Susceptible–Infected–Recovered) model to simulate the spread of an infectious disease in a closed population. It tracks the number of susceptible, infected, and recovered individuals over time and visualizes the results across multiple simulation runs.

### Model and simulation setup
- Population size: `N = 1,000`
- Initial infected individuals: `I₀ = 1`
- Initial recovered individuals: `R₀ = 0`
- Initial susceptible individuals: `S₀ = N − I₀ − R₀`
- Transmission parameter: `β = 0.05`
- Recovery parameter: `γ = 0.10`
- Time step: 1 day
- Simulation horizon: 160 days
- Number of independent simulations: 50

At each time step, new infections and recoveries are sampled from binomial distributions. The script plots the susceptible, infected, and recovered population paths for each simulation.

For the selected parameters, the basic reproduction number is `β / γ = 0.5`, indicating that the simulated outbreak tends to die out rather than grow into a large epidemic.

### Technologies
- Python
- NumPy
- Matplotlib

### Tổng quan dự án
Dự án cài đặt mô hình SIR (Susceptible–Infected–Recovered) ngẫu nhiên để mô phỏng sự lây lan của bệnh truyền nhiễm trong một quần thể khép kín. Mô hình theo dõi số người cảm nhiễm, đang nhiễm bệnh và đã hồi phục theo thời gian, đồng thời trực quan hóa kết quả qua nhiều lần mô phỏng.
### Mô hình và thiết lập mô phỏng
- Quy mô quần thể: N = 1.000
- Số người nhiễm ban đầu: I₀ = 1
- Số người hồi phục ban đầu: R₀ = 0
- Số người cảm nhiễm ban đầu: S₀ = N − I₀ − R₀
- Tham số lây nhiễm: β = 0,05
- Tham số hồi phục: γ = 0,10
- Bước thời gian: 1 ngày
- Thời gian mô phỏng: 160 ngày
- Số lần mô phỏng độc lập: 50
Ở mỗi bước thời gian, số ca nhiễm mới và số người hồi phục mới được lấy mẫu từ các phân phối nhị thức. Chương trình vẽ diễn biến của ba nhóm S, I và R trong từng lần mô phỏng.

Với bộ tham số đã chọn, số sinh sản cơ bản là β / γ = 0,5. Do đó, trong mô phỏng này, dịch bệnh có xu hướng tự suy giảm thay vì phát triển thành một đợt bùng phát lớn.
### Công nghệ sử dụng
- Python
- NumPy
- Matplotlib

### Run the simulation
Install the required packages:

```bash
pip install numpy matplotlib
