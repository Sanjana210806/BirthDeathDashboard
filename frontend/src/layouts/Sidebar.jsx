import "../styles/sidebar.css";

import { FaUserCircle } from "react-icons/fa";
import { NavLink } from "react-router-dom";

import secretariat from "../assets/images/secretariat.png";

function Sidebar() {
  return (
    <div className="sidebar">

      {/* Background Image */}
      <div
        className="sidebar-background"
        style={{
          backgroundImage: `url(${secretariat})`,
        }}
      ></div>

      {/* Glass Overlay */}
      <div className="sidebar-overlay"></div>

      <div className="sidebar-content">

        <div>

          {/* Header */}

          <div className="sidebar-header">

            <h2>Birth & Death</h2>

            <p>Analytics Dashboard</p>

          </div>

          {/* Profile */}

          <div className="profile-card">

            <div className="profile-avatar">

              <FaUserCircle />

            </div>

            <div className="profile-details">

              <h5>Administrator</h5>

              <p>Government User</p>

            </div>

          </div>

          {/* Navigation */}

          <ul className="menu">

            <NavLink
              to="/"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Dashboard</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/births"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Birth Statistics</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/deaths"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Death Statistics</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/districts"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>District Analysis</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/gram-panchayats"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Gram Panchayat</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/municipalities"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Municipality</span>
                </li>
              )}
            </NavLink>

            <NavLink
              to="/corporations"
              className="text-decoration-none"
            >
              {({ isActive }) => (
                <li className={isActive ? "active" : ""}>
                  <span>Corporation</span>
                </li>
              )}
            </NavLink>

          </ul>

        </div>

        {/* Footer */}

        <div className="sidebar-footer">

          © Government of Telangana

        </div>

      </div>

    </div>
  );
}

export default Sidebar;