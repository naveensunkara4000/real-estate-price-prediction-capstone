import { useState } from "react";
import { predictPrice } from "../services/api";
import React from "react";

function PriceForm({ onResult }) {
  const [formData, setFormData] = useState({
    area: "",
    bedrooms: "",
    bathrooms: "",
    age: "",
    location: "",
    property_type: ""
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const result = await predictPrice({
        area: Number(formData.area),
        bedrooms: Number(formData.bedrooms),
        bathrooms: Number(formData.bathrooms),
        age: Number(formData.age),
        location: formData.location,
        property_type: formData.property_type
      });

      onResult(result.predicted_price);
    } catch (error) {
      console.error("Prediction error:", error);
      alert("Prediction failed. Check backend.");
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="area" placeholder="Area" onChange={handleChange} />
      <input name="bedrooms" placeholder="Bedrooms" onChange={handleChange} />
      <input name="bathrooms" placeholder="Bathrooms" onChange={handleChange} />
      <input name="age" placeholder="Age" onChange={handleChange} />
      <input name="location" placeholder="Location" onChange={handleChange} />
      <input name="property_type" placeholder="Property Type" onChange={handleChange} />

      <button type="submit">Predict Price</button>
    </form>
  );
}

export default PriceForm;
