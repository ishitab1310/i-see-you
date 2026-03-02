import { useEffect, useState } from "react";
import axios from "axios";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from "recharts";

function KpiCard({ title, value }) {
  return (
    <div style={styles.card}>
      <h3 style={styles.cardTitle}>{title}</h3>
      <p style={styles.cardValue}>{value}</p>
    </div>
  );
}

function App() {
  const [dauData, setDauData] = useState([]);
  const [deviceData, setDeviceData] = useState([]);

  const [wau, setWau] = useState(0);
  const [mau, setMau] = useState(0);
  const [stickiness, setStickiness] = useState(0);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/metrics/dau")
      .then(res => {
        const formatted = Object.entries(res.data).map(([date, count]) => ({
          date,
          users: count,
        }));
        setDauData(formatted);
      });

    axios.get("http://127.0.0.1:8000/metrics/device-distribution")
      .then(res => {
        const formatted = Object.entries(res.data).map(([device, count]) => ({
          name: device,
          value: count,
        }));
        setDeviceData(formatted);
      });

    axios.get("http://127.0.0.1:8000/metrics/wau")
      .then(res => setWau(res.data.weekly_active_users));

    axios.get("http://127.0.0.1:8000/metrics/mau")
      .then(res => setMau(res.data.monthly_active_users));

    axios.get("http://127.0.0.1:8000/metrics/stickiness")
      .then(res => setStickiness(res.data.stickiness_ratio));

  }, []);

  return (
    <div style={styles.container}>
      <h1 style={styles.heading}>StreamSight Analytics</h1>

      <div style={styles.kpiContainer}>
        <KpiCard title="Weekly Active Users" value={wau} />
        <KpiCard title="Monthly Active Users" value={mau} />
        <KpiCard title="Stickiness Ratio" value={stickiness} />
      </div>

      <div style={styles.chartSection}>
        <div style={styles.chartBox}>
          <h2>Daily Active Users</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={dauData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="users" stroke="#3b82f6" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div style={styles.chartBox}>
          <h2>Device Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={deviceData}
                dataKey="value"
                nameKey="name"
                outerRadius={100}
                fill="#82ca9d"
                label
              >
                {deviceData.map((entry, index) => (
                  <Cell key={`cell-${index}`} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    padding: "40px",
    fontFamily: "Arial, sans-serif",
    backgroundColor: "#f5f7fa",
    minHeight: "100vh",
  },
  heading: {
    marginBottom: "30px",
  },
  kpiContainer: {
    display: "flex",
    gap: "20px",
    marginBottom: "40px",
  },
  card: {
    flex: 1,
    background: "#ffffff",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 4px 10px rgba(0,0,0,0.05)",
  },
  cardTitle: {
    fontSize: "14px",
    color: "#666",
  },
  cardValue: {
    fontSize: "28px",
    fontWeight: "bold",
    marginTop: "10px",
  },
  chartSection: {
    display: "flex",
    gap: "40px",
  },
  chartBox: {
    flex: 1,
    background: "#ffffff",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 4px 10px rgba(0,0,0,0.05)",
  },
};

export default App;