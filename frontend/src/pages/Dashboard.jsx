import React from "react";
import { useState } from "react";
import PriceForm from "../components/PriceForm";
import ResultCard from "../components/ResultCard";

function Dashboard() {
  const [price, setPrice] = useState(null);

  return (
    <div className="app-container">
      <h2>🏠 Real Estate Price Prediction</h2>

      <PriceForm onResult={setPrice} />

      {price && <ResultCard price={price} />}
    </div>
  );
}

export default Dashboard;
