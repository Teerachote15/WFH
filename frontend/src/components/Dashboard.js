import React, { useEffect, useState } from "react";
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
  const [liveStats, setLiveStats] = useState({ Low: 0, Medium: 0, High: 0, Total: 0 });
  const [datasetStats, setDatasetStats] = useState({ Low: 0, Medium: 0, High: 0, Total: 0 });

  // โหลด Live Stats
  useEffect(() => {
    fetch("http://localhost:5000/stats")
      .then(res => res.json())
      .then(data => setLiveStats(data))
      .catch(err => console.error(err));
  }, []);

  // โหลด Dataset Stats
  useEffect(() => {
    fetch("http://localhost:5000/dataset-stats")
      .then(res => res.json())
      .then(data => setDatasetStats(data))
      .catch(err => console.error(err));
  }, []);

  const datasetHighPercent =
    datasetStats.Total > 0
      ? ((datasetStats.High / datasetStats.Total) * 100).toFixed(1)
      : 0;

  const chartData = {
    labels: ["Low", "Medium", "High"],
    datasets: [
      {
        label: "Dataset Distribution (1800 Records)",
        data: [
          datasetStats.Low,
          datasetStats.Medium,
          datasetStats.High
        ],
        backgroundColor: ["#2ecc71", "#f39c12", "#e74c3c"],
      },
    ],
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
          <h3>Dataset Size</h3>
          <h2>{datasetStats.Total}</h2>
        </div>

        <div style={cardStyle}>
          <h3>Dataset High %</h3>
          <h2 style={{ color: "#e74c3c" }}>{datasetHighPercent}%</h2>
        </div>

        <div style={cardStyle}>
          <h3>Live Predictions</h3>
          <h2>{liveStats.Total}</h2>
        </div>

        <div style={cardStyle}>
          <h3>Model Status</h3>
          <h2 style={{ color: "#2ecc71" }}>Active</h2>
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
        <Bar data={chartData} />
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