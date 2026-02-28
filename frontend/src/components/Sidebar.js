import React from "react";

function Sidebar({ setPage }) {
  return (
    <div className="sidebar">
      <h2>WFH Analytics</h2>
      <button onClick={() => setPage("dashboard")}>Dashboard</button>
      <button onClick={() => setPage("predict")}>Predict</button>
    </div>
  );
}

export default Sidebar;