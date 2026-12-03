
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  ArrowLeft,
  Activity,
  Search,
  ClipboardList,
  Save,
  RefreshCw,
  History,
} from "lucide-react";
import API from "../services/api";
import "./Screening.css";

function Screening() {
  const navigate = useNavigate();

  const [patients, setPatients] = useState([]);
  const [patientId, setPatientId] = useState("");
  const [screeningType, setScreeningType] = useState("General Health Checkup");
  const [symptoms, setSymptoms] = useState("");
  const [bloodPressure, setBloodPressure] = useState("");
  const [temperature, setTemperature] = useState("");
  const [search, setSearch] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  // Screening History states
  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [historyError, setHistoryError] = useState("");

  const loadPatients = async () => {
    try {
      const response = await API.get("/patients/");
      setPatients(response.data);
    } catch (error) {
      setMessage(
        error.response?.data?.detail || "Unable to load patients."
      );
    }
  };

  // Load screening history for selected patient
  const loadScreeningHistory = async (id) => {
    if (!id) {
      setHistory([]);
      return;
    }

    try {
      setHistoryLoading(true);
      setHistoryError("");

      const response = await API.get(`/screenings/${id}`);
      setHistory(response.data);
    } catch (error) {
      setHistory([]);
      setHistoryError(
        error.response?.data?.detail ||
          "Unable to load screening history."
      );
    } finally {
      setHistoryLoading(false);
    }
  };

  useEffect(() => {
    loadPatients();
  }, []);

  // Automatically load history when patient changes
  useEffect(() => {
    if (patientId) {
      loadScreeningHistory(patientId);
    } else {
      setHistory([]);
      setHistoryError("");
    }
  }, [patientId]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");

    if (!patientId) {
      setMessage("Please select a patient.");
      return;
    }

    const data = {
      patient_id: Number(patientId),
      screening_type: screeningType,
      symptoms,
      blood_pressure: bloodPressure,
      temperature,
    };

    try {
      setLoading(true);

      await API.post("/screenings/", data);

      setMessage("Screening recorded successfully!");

      setSymptoms("");
      setBloodPressure("");
      setTemperature("");
      setScreeningType("General Health Checkup");

      // Refresh history after saving
      await loadScreeningHistory(patientId);
    } catch (error) {
      setMessage(
        error.response?.data?.detail || "Failed to record screening."
      );
    } finally {
      setLoading(false);
    }
  };

  const filteredPatients = patients.filter((patient) =>
    `${patient.name} ${patient.patient_code}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="screening-page">
      <div className="screening-header">
        <button
          className="screening-back"
          onClick={() => navigate("/dashboard")}
        >
          <ArrowLeft size={18} /> Back to Dashboard
        </button>

        <div className="screening-heading">
          <div className="screening-icon">
            <Activity size={28} />
          </div>
          <div>
            <h1>Patient Screening</h1>
            <p>Record and manage patient health screening details</p>
          </div>
        </div>
      </div>

      <div className="screening-card">
        <div className="screening-card-title">
          <ClipboardList size={22} />
          <div>
            <h2>New Screening Record</h2>
            <p>Enter the patient's health information below</p>
          </div>
        </div>

        {message && (
          <div className="screening-message" role="alert">
            {message}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="screening-search">
            <label>Search Patient</label>
            <div className="screening-search-box">
              <Search size={18} />
              <input
                type="text"
                placeholder="Search by patient name or code"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
              />
            </div>
          </div>

          <div className="screening-field">
            <label>Select Patient *</label>
            <select
              value={patientId}
              onChange={(e) => setPatientId(e.target.value)}
              required
            >
              <option value="">Choose a patient</option>
              {filteredPatients.map((patient) => (
                <option key={patient.id} value={patient.id}>
                  {patient.name} - {patient.patient_code}
                </option>
              ))}
            </select>
          </div>

          <div className="screening-field">
            <label>Screening Type *</label>
            <select
              value={screeningType}
              onChange={(e) => setScreeningType(e.target.value)}
              required
            >
              <option>General Health Checkup</option>
              <option>Fever Screening</option>
              <option>Blood Pressure Check</option>
              <option>Diabetes Screening</option>
              <option>Other</option>
            </select>
          </div>

          <div className="screening-field">
            <label>Symptoms</label>
            <textarea
              rows="3"
              placeholder="Enter patient symptoms"
              value={symptoms}
              onChange={(e) => setSymptoms(e.target.value)}
            />
          </div>

          <div className="screening-grid">
            <div className="screening-field">
              <label>Blood Pressure</label>
              <input
                type="text"
                placeholder="Example: 120/80"
                value={bloodPressure}
                onChange={(e) => setBloodPressure(e.target.value)}
              />
            </div>

            <div className="screening-field">
              <label>Temperature (°F)</label>
              <input
                type="number"
                step="0.1"
                placeholder="Example: 98.6"
                value={temperature}
                onChange={(e) => setTemperature(e.target.value)}
              />
            </div>
          </div>

          <div className="screening-actions">
            <button type="submit" disabled={loading}>
              <Save size={18} />
              {loading ? "Saving..." : "Save Screening"}
            </button>

            <button
              type="button"
              className="screening-reset"
              onClick={() => {
                setPatientId("");
                setScreeningType("General Health Checkup");
                setSymptoms("");
                setBloodPressure("");
                setTemperature("");
                setSearch("");
                setMessage("");
                setHistory([]);
                setHistoryError("");
              }}
            >
              <RefreshCw size={17} /> Reset
            </button>
          </div>
        </form>
      </div>

      {/* Screening History */}
      <div className="screening-card screening-history-card">
        <div className="screening-card-title">
          <History size={22} />
          <div>
            <h2>Screening History</h2>
            <p>Previous health screening records of selected patient</p>
          </div>
        </div>

        {!patientId && (
          <p>Please select a patient to view screening history.</p>
        )}

        {patientId && historyLoading && (
          <p>Loading screening history...</p>
        )}

        {patientId && historyError && (
          <p className="screening-message">{historyError}</p>
        )}

        {patientId &&
          !historyLoading &&
          !historyError &&
          history.length === 0 && (
            <p>No screening records found for this patient.</p>
          )}

        {patientId && history.length > 0 && (
          <div className="screening-history-list">
            {history.map((record) => (
              <div className="screening-history-item" key={record.id}>
                <h3>{record.screening_type}</h3>

                <p>
                  <strong>Symptoms:</strong>{" "}
                  {record.symptoms || "Not recorded"}
                </p>

                <p>
                  <strong>Blood Pressure:</strong>{" "}
                  {record.blood_pressure || "Not recorded"}
                </p>

                <p>
                  <strong>Temperature:</strong>{" "}
                  {record.temperature
                    ? `${record.temperature} °F`
                    : "Not recorded"}
                </p>

                <p>
                  <strong>Screening ID:</strong> {record.id}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Screening;
