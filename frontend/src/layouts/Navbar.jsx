import "../styles/navbar.css";

import {
  FaBell,
  FaSearch,
  FaUserCircle,
} from "react-icons/fa";

function Navbar() {

  const today = new Date().toLocaleDateString();

  return (

    <nav className="navbar-custom">

      <div className="search-box">

        <FaSearch />

        <input
          type="text"
          placeholder="Search District..."
        />

      </div>

      <div className="navbar-right">

        <div className="date-box">

          {today}

        </div>

        <FaBell className="nav-icon" />

        <FaUserCircle className="profile" />

      </div>

    </nav>

  );

}

export default Navbar;