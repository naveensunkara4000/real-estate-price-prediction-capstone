import React from "react";

function ResultCard({ price }) {
  return (
    <div className="result-card">
      <h3>Estimated Property Value</h3>
      <p>₹ {price.toLocaleString()}</p>
    </div>
  );
}

export default ResultCard;
