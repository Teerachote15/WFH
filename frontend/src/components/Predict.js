import React, { useState } from "react";
import axios from "axios";

function Predict() {
  const [form, setForm] = useState({
    day_type: "Weekday",
    work_hours: "",
    screen_time_hours: "",
    meetings_count: "",
    breaks_taken: "",
    after_hours_work: "",
    sleep_hours: "",
    task_completion_rate: "",
    burnout_score: "",
  });

  const [prediction, setPrediction] = useState("");
  const [probability, setProbability] = useState({});
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async () => {
    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:5000/predict", {
        ...form,
        work_hours: Number(form.work_hours),
        screen_time_hours: Number(form.screen_time_hours),
        meetings_count: Number(form.meetings_count),
        breaks_taken: Number(form.breaks_taken),
        after_hours_work: Number(form.after_hours_work),
        sleep_hours: Number(form.sleep_hours),
        task_completion_rate: Number(form.task_completion_rate),
        burnout_score: Number(form.burnout_score),
      });

      setPrediction(res.data.prediction);
      setProbability(res.data.probability || {});
    } catch (err) {
      alert("Error connecting to API");
    }
    setLoading(false);
  };

  const getColor = () => {
    if (prediction === "Low") return "#2ecc71";
    if (prediction === "Medium") return "#f39c12";
    if (prediction === "High") return "#e74c3c";
    return "#333";
  };

  const getRecommendation = () => {
    if (prediction === "Low")
      return "Employee shows healthy work balance.";
    if (prediction === "Medium")
      return "Moderate burnout risk. Recommend increasing rest time.";
    if (prediction === "High")
      return "High burnout risk! Immediate workload adjustment recommended.";
    return "";
  };

  return (
    <div style={{ padding: "30px", background: "#f4f6f9", minHeight: "100vh" }}>
      <h1 style={{ marginBottom: "20px" }}>Burnout Prediction</h1>

      {/* FORM CARD */}
      <div
        style={{
          background: "white",
          padding: "30px",
          borderRadius: "12px",
          boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
          maxWidth: "900px",
        }}
      >
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: "20px",
          }}
        >
          {/* Weekday (ไม่มี label ด้านบน) */}
          <select
            name="day_type"
            value={form.day_type}
            onChange={handleChange}
            style={{ padding: "10px", borderRadius: "6px" }}
          >
            <option value="Weekday">Weekday</option>
            <option value="Weekend">Weekend</option>
          </select>

          {/* Work Hours */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Work Hours</label>
            <input
              type="number"
              name="work_hours"
              value={form.work_hours}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Screen Time */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Screen Time (Hours)</label>
            <input
              type="number"
              name="screen_time_hours"
              value={form.screen_time_hours}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Meetings Count */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Meetings Count</label>
            <input
              type="number"
              name="meetings_count"
              value={form.meetings_count}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Breaks Taken */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Breaks Taken</label>
            <input
              type="number"
              name="breaks_taken"
              value={form.breaks_taken}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* After Hours Work */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>After Hours Work</label>
            <input
              type="number"
              name="after_hours_work"
              value={form.after_hours_work}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Sleep Hours */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Sleep Hours</label>
            <input
              type="number"
              name="sleep_hours"
              value={form.sleep_hours}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Task Completion Rate */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Task Completion Rate (%)</label>
            <input
              type="number"
              name="task_completion_rate"
              value={form.task_completion_rate}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>

          {/* Burnout Score */}
          <div style={{ display: "flex", flexDirection: "column" }}>
            <label>Burnout Score</label>
            <input
              type="number"
              name="burnout_score"
              value={form.burnout_score}
              onChange={handleChange}
              style={{ padding: "10px", borderRadius: "6px" }}
            />
          </div>
        </div>

        <button
          onClick={handleSubmit}
          disabled={loading}
          style={{
            marginTop: "25px",
            padding: "12px 25px",
            background: "#34495e",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
            fontWeight: "bold",
          }}
        >
          {loading ? "Predicting..." : "Predict"}
        </button>
      </div>

      {/* RESULT CARD */}
      {prediction && (
        <div
          style={{
            marginTop: "30px",
            background: "#fff",
            padding: "25px",
            borderRadius: "12px",
            boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
            maxWidth: "900px",
          }}
        >
          <h2 style={{ color: getColor() }}>
            Burnout Risk: {prediction}
          </h2>

          <p style={{ marginBottom: "20px" }}>
            {getRecommendation()}
          </p>

          {Object.keys(probability).map((key) => (
            <div key={key} style={{ marginBottom: "15px" }}>
              <div style={{ marginBottom: "5px" }}>
                {key}: {(probability[key] * 100).toFixed(2)}%
              </div>
              <div
                style={{
                  height: "12px",
                  background: "#eee",
                  borderRadius: "6px",
                }}
              >
                <div
                  style={{
                    width: `${probability[key] * 100}%`,
                    height: "100%",
                    background: getColor(),
                    borderRadius: "6px",
                  }}
                />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default Predict;