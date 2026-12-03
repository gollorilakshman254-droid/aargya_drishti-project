
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import API from "../services/api";

import {
  Users,
  Activity,
  CalendarDays,
  ClipboardList,
  HeartPulse,
  LogOut
} from "lucide-react";

function Dashboard() {
  const navigate = useNavigate();

  const [user, setUser] = useState(null);

  useEffect(() => {
    API.get("/auth/me")
      .then((response) => {
        setUser(response.data);
      })
      .catch(() => {
        sessionStorage.removeItem("ad_token");
        window.location.href = "/";
      });
  }, []);

  const logout = () => {
    sessionStorage.removeItem("ad_token");
    window.location.href = "/";
  };

  const cards = [
    {
      title: "Patients",
      value: "0",
      icon: Users,
      path: "/patients"
    },
    {
      title: "Screenings",
      value: "0",
      icon: Activity,
      path: "/screening"
    },
    {
      title: "Appointments",
      value: "0",
      icon: CalendarDays,
      path: null
    },
    {
      title: "Follow-ups",
      value: "0",
      icon: ClipboardList,
      path: null
    }
  ];

  return (
    <div style={{
      padding: "30px",
      fontFamily: "Arial",
      minHeight: "100vh",
      background: "#f8fafc"
    }}>

      <header style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        flexWrap: "wrap",
        gap: "15px"
      }}>
        <h2 style={{
          display: "flex",
          alignItems: "center",
          gap: "10px",
          color: "#087f8c"
        }}>
          <HeartPulse size={30} />
          Aarogya Drishti
        </h2>

        <button
          onClick={logout}
          style={{
            padding: "10px 18px",
            background: "#dc2626",
            color: "white",
            border: "none",
            borderRadius: "7px",
            cursor: "pointer",
            display: "flex",
            alignItems: "center",
            gap: "8px"
          }}
        >
          <LogOut size={16} />
          Logout
        </button>
      </header>

      <section style={{ marginTop: "35px" }}>
        <h1>Health Worker Dashboard</h1>

        <p style={{ color: "#64748b" }}>
          Welcome, {user?.name || "Health Worker"}!
        </p>

        <p style={{ color: "#64748b" }}>
          Manage healthcare services and patient information.
        </p>
      </section>

      <div style={{
        display: "grid",
        gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
        gap: "20px",
        marginTop: "30px"
      }}>

        {cards.map((card) => {
          const Icon = card.icon;

          return (
            <div
              key={card.title}
              onClick={() => {
                if (card.path) {
                  navigate(card.path);
                }
              }}
              style={{
                padding: "25px",
                borderRadius: "12px",
                background: "white",
                border: "1px solid #dce9e9",
                boxShadow: "0 3px 10px rgba(0,0,0,0.05)",
                cursor: card.path ? "pointer" : "default",
                transition: "0.2s"
              }}
            >
              <Icon size={30} color="#087f8c" />

              <h3>{card.title}</h3>

              <h2 style={{ color: "#087f8c" }}>
                {card.value}
              </h2>

              {card.path && (
                <p style={{
                  color: "#087f8c",
                  fontSize: "13px"
                }}>
                  Click to view {card.title.toLowerCase()} →
                </p>
              )}

            </div>
          );
        })}

      </div>

    </div>
  );
}

export default Dashboard;
