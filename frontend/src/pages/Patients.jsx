
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import {
  ArrowLeft,
  Plus,
  Search,
  Users,
  Eye,
  Edit,
  Trash2,
  X
} from "lucide-react";

import API from "../services/api";

function Patients() {
  const navigate = useNavigate();

  const [patients, setPatients] = useState([]);
  const [search, setSearch] = useState("");
  const [showForm, setShowForm] = useState(false);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const [selectedPatient, setSelectedPatient] = useState(null);
  const [editingPatient, setEditingPatient] = useState(null);

  const emptyForm = {
    name: "",
    age: "",
    sex: "",
    phone: "",
    village: "",
    habitation: "",
    gram_panchayat: "",
    mandal: ""
  };

  const [form, setForm] = useState(emptyForm);

  // Load all patients
  const loadPatients = async () => {
    try {
      const response = await API.get("/patients/");
      setPatients(response.data);
      setError("");
    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to load patients."
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadPatients();
  }, []);

  // Form input change
  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    });
  };

  // Create or update patient
  const handleSubmit = async (e) => {
    e.preventDefault();

    setMessage("");
    setError("");
    setSaving(true);

    try {
      const payload = {
        ...form,
        age: Number(form.age),
        phone: form.phone || null,
        habitation: form.habitation || null,
        gram_panchayat: form.gram_panchayat || null
      };

      if (editingPatient) {
        await API.put(
          `/patients/${editingPatient.id}`,
          payload
        );

        setMessage("Patient updated successfully!");
      } else {
        await API.post("/patients/", payload);

        setMessage("Patient registered successfully!");
      }

      setForm(emptyForm);
      setShowForm(false);
      setEditingPatient(null);

      await loadPatients();

    } catch (err) {
      setError(
        err.response?.data?.detail
          ? JSON.stringify(err.response.data.detail)
          : "Operation failed."
      );
    } finally {
      setSaving(false);
    }
  };

  // Open edit form
  const handleEdit = (patient) => {
    setEditingPatient(patient);

    setForm({
      name: patient.name || "",
      age: String(patient.age || ""),
      sex: patient.sex || "",
      phone: patient.phone || "",
      village: patient.village || "",
      habitation: patient.habitation || "",
      gram_panchayat: patient.gram_panchayat || "",
      mandal: patient.mandal || ""
    });

    setSelectedPatient(null);
    setShowForm(true);

    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  // Delete patient
  const handleDelete = async (patient) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete ${patient.name}?`
    );

    if (!confirmed) return;

    setMessage("");
    setError("");

    try {
      await API.delete(`/patients/${patient.id}`);

      setMessage("Patient deleted successfully!");

      if (selectedPatient?.id === patient.id) {
        setSelectedPatient(null);
      }

      await loadPatients();

    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to delete patient."
      );
    }
  };

  // Cancel form
  const cancelForm = () => {
    setShowForm(false);
    setEditingPatient(null);
    setForm(emptyForm);
  };

  // Search patients
  const filteredPatients = patients.filter((patient) =>
    `${patient.name} ${patient.patient_code} ${patient.village}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  const inputStyle = {
    width: "100%",
    padding: "11px",
    border: "1px solid #d1d5db",
    borderRadius: "7px",
    boxSizing: "border-box"
  };

  const actionButton = {
    padding: "8px",
    border: "none",
    borderRadius: "6px",
    cursor: "pointer",
    marginRight: "5px"
  };

  return (
    <div style={{
      padding: "30px",
      fontFamily: "Arial",
      minHeight: "100vh",
      background: "#f8fafc"
    }}>

      {/* Back Button */}
      <button onClick={() => navigate("/dashboard")}>
        <ArrowLeft size={16} /> Back to Dashboard
      </button>

      {/* Page Header */}
      <div style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        flexWrap: "wrap",
        gap: "15px",
        marginTop: "25px"
      }}>
        <div>
          <h1>
            <Users size={25} /> Patients
          </h1>
          <p>Manage registered patients</p>
        </div>

        <button
          onClick={() => {
            if (showForm) {
              cancelForm();
            } else {
              setEditingPatient(null);
              setForm(emptyForm);
              setShowForm(true);
            }
          }}
          style={{
            padding: "12px 18px",
            background: "#087f8c",
            color: "white",
            border: "none",
            borderRadius: "7px",
            cursor: "pointer"
          }}
        >
          <Plus size={16} />
          {showForm ? "Close Form" : "Add Patient"}
        </button>
      </div>

      {/* Messages */}
      {message && (
        <p style={{ color: "green" }}>{message}</p>
      )}

      {error && (
        <p style={{ color: "red" }}>{error}</p>
      )}

      {/* Registration / Edit Form */}
      {showForm && (
        <form
          onSubmit={handleSubmit}
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
            gap: "15px",
            padding: "20px",
            marginTop: "20px",
            background: "white",
            border: "1px solid #ddd",
            borderRadius: "10px"
          }}
        >
          <h2 style={{ gridColumn: "1 / -1" }}>
            {editingPatient ? "Edit Patient" : "Register New Patient"}
          </h2>

          <input
            style={inputStyle}
            name="name"
            placeholder="Patient Name"
            value={form.name}
            onChange={handleChange}
            minLength="2"
            required
          />

          <input
            style={inputStyle}
            name="age"
            type="number"
            placeholder="Age"
            value={form.age}
            onChange={handleChange}
            min="1"
            max="120"
            required
          />

          <select
            style={inputStyle}
            name="sex"
            value={form.sex}
            onChange={handleChange}
            required
          >
            <option value="">Select Sex</option>
            <option value="Male">Male</option>
            <option value="Female">Female</option>
            <option value="Other">Other</option>
          </select>

          <input
            style={inputStyle}
            name="phone"
            placeholder="Phone Number"
            value={form.phone}
            onChange={handleChange}
            maxLength="15"
          />

          <input
            style={inputStyle}
            name="village"
            placeholder="Village"
            value={form.village}
            onChange={handleChange}
            required
          />

          <input
            style={inputStyle}
            name="habitation"
            placeholder="Habitation"
            value={form.habitation}
            onChange={handleChange}
          />

          <input
            style={inputStyle}
            name="gram_panchayat"
            placeholder="Gram Panchayat"
            value={form.gram_panchayat}
            onChange={handleChange}
          />

          <input
            style={inputStyle}
            name="mandal"
            placeholder="Mandal"
            value={form.mandal}
            onChange={handleChange}
            required
          />

          <div style={{
            gridColumn: "1 / -1",
            display: "flex",
            gap: "10px"
          }}>
            <button
              type="submit"
              disabled={saving}
              style={{
                padding: "12px 20px",
                background: "#087f8c",
                color: "white",
                border: "none",
                borderRadius: "7px",
                cursor: "pointer"
              }}
            >
              {saving
                ? "Saving..."
                : editingPatient
                  ? "Update Patient"
                  : "Register Patient"}
            </button>

            <button
              type="button"
              onClick={cancelForm}
              style={{
                padding: "12px 20px",
                background: "#64748b",
                color: "white",
                border: "none",
                borderRadius: "7px",
                cursor: "pointer"
              }}
            >
              Cancel
            </button>
          </div>
        </form>
      )}

      {/* Patient Details */}
      {selectedPatient && (
        <div style={{
          background: "white",
          padding: "20px",
          marginTop: "25px",
          borderRadius: "10px",
          border: "1px solid #ddd"
        }}>
          <div style={{
            display: "flex",
            justifyContent: "space-between"
          }}>
            <h2>Patient Details</h2>

            <button
              onClick={() => setSelectedPatient(null)}
              style={actionButton}
            >
              <X size={18} />
            </button>
          </div>

          <p><b>Patient Code:</b> {selectedPatient.patient_code}</p>
          <p><b>Name:</b> {selectedPatient.name}</p>
          <p><b>Age:</b> {selectedPatient.age}</p>
          <p><b>Sex:</b> {selectedPatient.sex}</p>
          <p><b>Phone:</b> {selectedPatient.phone || "-"}</p>
          <p><b>Village:</b> {selectedPatient.village}</p>
          <p><b>Habitation:</b> {selectedPatient.habitation || "-"}</p>
          <p><b>Gram Panchayat:</b> {selectedPatient.gram_panchayat || "-"}</p>
          <p><b>Mandal:</b> {selectedPatient.mandal}</p>
        </div>
      )}

      {/* Search */}
      <div style={{
        display: "flex",
        alignItems: "center",
        gap: "10px",
        margin: "25px 0"
      }}>
        <Search size={20} />

        <input
          style={{ ...inputStyle, maxWidth: "400px" }}
          placeholder="Search by name, code or village..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {/* Patient List */}
      <div style={{
        background: "white",
        padding: "20px",
        borderRadius: "10px",
        border: "1px solid #ddd"
      }}>
        <h2>Patient List</h2>

        {loading ? (
          <p>Loading patients...</p>
        ) : (
          <div style={{ overflowX: "auto" }}>
            <table style={{
              width: "100%",
              borderCollapse: "collapse",
              textAlign: "left"
            }}>
              <thead>
                <tr style={{ background: "#eaf4f4" }}>
                  <th style={{ padding: "12px" }}>Patient Code</th>
                  <th style={{ padding: "12px" }}>Name</th>
                  <th style={{ padding: "12px" }}>Age</th>
                  <th style={{ padding: "12px" }}>Sex</th>
                  <th style={{ padding: "12px" }}>Phone</th>
                  <th style={{ padding: "12px" }}>Village</th>
                  <th style={{ padding: "12px" }}>Mandal</th>
                  <th style={{ padding: "12px" }}>Actions</th>
                </tr>
              </thead>

              <tbody>
                {filteredPatients.map((patient) => (
                  <tr key={patient.id}>
                    <td style={{ padding: "12px" }}>
                      {patient.patient_code}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.name}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.age}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.sex}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.phone || "-"}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.village}
                    </td>

                    <td style={{ padding: "12px" }}>
                      {patient.mandal}
                    </td>

                    <td style={{
                      padding: "12px",
                      whiteSpace: "nowrap"
                    }}>
                      <button
                        title="View Details"
                        onClick={() => {
                          setSelectedPatient(patient);
                          setShowForm(false);
                          setEditingPatient(null);
                        }}
                        style={{
                          ...actionButton,
                          background: "#dbeafe",
                          color: "#1d4ed8"
                        }}
                      >
                        <Eye size={17} />
                      </button>

                      <button
                        title="Edit Patient"
                        onClick={() => handleEdit(patient)}
                        style={{
                          ...actionButton,
                          background: "#fef3c7",
                          color: "#92400e"
                        }}
                      >
                        <Edit size={17} />
                      </button>

                      <button
                        title="Delete Patient"
                        onClick={() => handleDelete(patient)}
                        style={{
                          ...actionButton,
                          background: "#fee2e2",
                          color: "#dc2626"
                        }}
                      >
                        <Trash2 size={17} />
                      </button>
                    </td>
                  </tr>
                ))}

                {filteredPatients.length === 0 && (
                  <tr>
                    <td
                      colSpan="8"
                      style={{
                        padding: "20px",
                        textAlign: "center"
                      }}
                    >
                      No patients found.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Patients;
