import { useState } from "react";
import ButtonExample from "./ButtonExample.jsx";
import StatusMessage from "./StatusMessage.jsx";
import ImageExample from "./ImageExample.jsx";
import reactLogo from "./assets/react.svg";
import viteLogo from "/vite.svg";

export default function App() {
  // State to track login status
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  // Event handlers
  function handleLoginClick() {

    alert("logging in ");
    setIsLoggedIn(true);
  }

  function handleLogoutClick() {
    alert("logging out")
    setIsLoggedIn(false);
  }

  function handleImageClick() {
    if (isLoggedIn) {
      alert("Welcome back! Youre already logged in")
    } else { 
      alert("youre not logged in")
    }
  }

  return (
    <div>
      <h1>Props & Conditional Rendering Example</h1>

      {/* Conditional message based on login state */}
      <StatusMessage isLoggedIn={isLoggedIn} />

      {/* Two reusable buttons with different props */}
      <ButtonExample
        className="green-button"
        text="Log In"
        onClick={handleLoginClick}
      />
      <ButtonExample
        className="red-button"
        text="Log Out"
        onClick={handleLogoutClick}
      />
      <ImageExample
      className="image-box"
      onClick={handleImageClick}
      src={isLoggedIn ? reactLogo : viteLogo}
      alt={isLoggedIn ? "reactlogo": "vitelogo"}
      text={
        isLoggedIn
        ? " you are logged in - heres the react logo"
        : "You are logged out - heres the vite logo "
      }
    />
    </div>
  );
}
