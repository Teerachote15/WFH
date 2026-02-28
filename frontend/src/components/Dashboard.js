import React from "react";
import { Bar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function Dashboard() {
  // 🔥 Mock Data (เปลี่ยนเป็น API จริงภายหลังได้)
  const burnoutData = [5, 10, 3];

  const totalPredictions = burnoutData.reduce((a, b) => a + b, 0);
  const highRiskPercent = ((burnoutData[2] / totalPredictions) * 100).toFixed(1);

  const data = {
    labels: ["Low", "Medium", "High"],
    datasets: [
      {
        label: "Burnout Distribution",
        data: burnoutData,
        backgroundColor: ["#2ecc71", "#f39c12", "#e74c3c"],
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: { display: false },
      title: {
        display: true,
        text: "Employee Burnout Risk Distribution",
      },
    },
  };

  return (
    <div style={{ padding: "30px" }}>
      <h1 style={{ marginBottom: "25px" }}>Dashboard Overview</h1>

      {/* KPI CARDS */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4, 1fr)",
          gap: "20px",
          marginBottom: "30px",
        }}
      >
        <div style={cardStyle}>
          <h3>Total Predictions</h3>
          <h2>{totalPredictions}</h2>
        </div>

        <div style={cardStyle}>
          <h3>High Risk %</h3>
          <h2 style={{ color: "#e74c3c" }}>{highRiskPercent}%</h2>
        </div>

        <div style={cardStyle}>
          <h3>Model Status</h3>
          <h2 style={{ color: "#2ecc71" }}>Active</h2>
        </div>

        <div style={cardStyle}>
          <h3>API Endpoint</h3>
          <h2>/predict</h2>
        </div>
      </div>

      {/* CHART */}
      <div
        style={{
          background: "white",
          padding: "25px",
          borderRadius: "12px",
          boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
          marginBottom: "30px",
        }}
      >
        <Bar data={data} options={options} />
      </div>

      {/* INSIGHT BOX */}
      <div
        style={{
          background: "#f8f9fa",
          padding: "20px",
          borderLeft: "6px solid #3498db",
          borderRadius: "8px",
        }}
      >
        <h3>Insight</h3>
        <p>
          Employees with lower sleep hours and higher after-hours work tend to
          show Medium to High burnout risk. Consider workload balancing
          strategies.
        </p>
      </div>
    </div>
  );
}

const cardStyle = {
  background: "white",
  padding: "20px",
  borderRadius: "12px",
  boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
};

export default Dashboard;