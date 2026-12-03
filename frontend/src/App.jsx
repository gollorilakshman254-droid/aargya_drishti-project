
import { useState } from "react";
import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
  useNavigate,
} from "react-router-dom";

import {
  HeartPulse,
  Eye,
  EyeOff,
  ShieldCheck,
} from "lucide-react";

import API from "./services/api";
import Dashboard from "./pages/Dashboard";
import Patients from "./pages/Patients";
import Screening from "./pages/Screening";

import "./App.css";

function Login() {
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");


const handleLogin = async (e) => {
  e.preventDefault();
  setError("");
  setLoading(true);

  try {
    const response = await API.post("/auth/login", {
      email: email,
      password: password,
    });

    sessionStorage.setItem("ad_token", response.data.access_token);

    await API.get("/auth/me");

    navigate("/dashboard");
  } catch (err) {
    sessionStorage.removeItem("ad_token");

    setError(
      err.response?.data?.detail || "Login failed. Please check your details."
    );
  } finally {
    setLoading(false);
  }
};


  return (
    <div className="login-page">
      <div className="login-container">

        <div className="login-logo">
          <HeartPulse size={38} />
        </div>

        <h1>Aarogya Drishti</h1>

        <p className="login-subtitle">
          Digital Healthcare Support for Tribal Communities
        </p>

        <form onSubmit={handleLogin}>

          <div className="login-field">
            <label>Email Address</label>

            <input
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="login-field">
            <label>Password</label>

            <div className="password-input">
              <input
                type={showPassword ? "text" : "password"}
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />

              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
              >
                {showPassword ? <EyeOff size={19} /> : <Eye size={19} />}
              </button>
            </div>
          </div>

          {error && (
            <div className="login-error">
              {error}
            </div>
          )}

          <button
            type="submit"
            className="login-button"
            disabled={loading}
          >
            {loading ? "Signing in..." : "Sign In"}
          </button>

        </form>

        <div className="security-note">
          <ShieldCheck size={17} />
          Secure Healthcare Access
        </div>

      </div>
    </div>
  );
}

function ProtectedRoute({ children }) {
  const token = sessionStorage.getItem("ad_token");

  if (!token) {
    return <Navigate to="/" replace />;
  }

  return children;
}

function AppRoutes() {
  return (
    <Routes>

      <Route path="/" element={<Login />} />

      <Route
        path="/dashboard"
        element={
          <ProtectedRoute>
            <Dashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/patients"
        element={
          <ProtectedRoute>
            <Patients />
          </ProtectedRoute>
        }
      />

      <Route
        path="/screening"
        element={
          <ProtectedRoute>
            <Screening />
          </ProtectedRoute>
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />

    </Routes>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AppRoutes />
    </BrowserRouter>
  );
}

export default App;
