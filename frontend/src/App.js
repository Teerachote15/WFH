import React, { useState } from "react";
import Sidebar from "./components/Sidebar";
import Dashboard from "./components/Dashboard";
import Predict from "./components/Predict";
import "./App.css";

function App() {
  const [page, setPage] = useState("dashboard");

  return (
    <div className="app">
      <Sidebar setPage={setPage} />
      <div className="content">
        {page === "dashboard" && <Dashboard />}
        {page === "predict" && <Predict />}
      </div>
    </div>
  );
}

export default App;