import React from "react";

const Navbar = () => {
  return (
    <nav style={styles.nav}>
      <h2>🏢  Real Estate Price Predictor</h2>
    </nav>
  );
};

const styles = {
  nav: {
    padding: "15px",
    backgroundColor: "#1f2937",
    color: "#ffffff",
    textAlign: "center",
  },
};

export default Navbar;
