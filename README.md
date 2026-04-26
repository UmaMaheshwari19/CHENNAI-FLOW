# CHENNAI-FLOW

# 🚦 Chennai Traffic AI  
### Smart Adaptive Traffic Signal Control using Reinforcement Learning

---

## 📌 Overview
Traffic congestion in Chennai is a major challenge due to fixed-time signal systems that cannot adapt to real-time traffic conditions.  

**Namma Traffic AI** is an AI-driven solution that uses **Reinforcement Learning (RL)** to dynamically control traffic signals across multiple intersections, reducing congestion, waiting time, and improving overall traffic flow.

---

## 🎯 Problem Statement
- Fixed traffic signals do not adapt to real-time conditions  
- Leads to long queues, delays, and inefficient traffic flow  
- Existing systems lack coordination across intersections  

---

## 💡 Our Solution
We developed a **Reinforcement Learning-based adaptive traffic signal system** that:
- Learns traffic patterns from simulation data  
- Adjusts signal timings dynamically  
- Optimizes traffic flow across multiple intersections  

---

## 🧠 AI/ML Approach
- **Model:** Deep Reinforcement Learning (PPO)  
- **Environment:** SUMO (Simulation of Urban Mobility)  
- **State Inputs:** Queue length, signal phase, waiting time, time of day  
- **Actions:** Extend, switch, or hold signal phases  
- **Reward:** Minimize delay, reduce queue length, maximize throughput  

---

## 🏗️ System Architecture

Traffic Data → Data Processing → Feature Engineering → RL Agent → Signal Decisions → Performance Evaluation



---

## 📊 Results
| Metric | Baseline | Improved Model | Improvement |
|--------|----------|---------------|------------|
| Average Delay | 85 sec | 65 sec | ↓ 23% |
| Queue Length | 40 vehicles | 31 vehicles | ↓ 22% |
| Throughput | 1000 veh/hr | 1180 veh/hr | ↑ 18% |

---

## ⚙️ Tech Stack
- Python  
- SUMO Simulation  
- TensorFlow / PyTorch  
- OpenAI Gym  
- NumPy, Pandas  

**📈 Future Improvements**
Real-time data integration from traffic sensors
Scaling to city-wide deployment
Better modeling of mixed traffic (two-wheelers)

