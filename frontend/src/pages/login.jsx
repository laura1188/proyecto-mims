// src/pages/Login.jsx
import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

export default function Login() {
  const [formData, setFormData] = useState({ username: "", password: "" });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
    setError("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await axios.post(
        "http://localhost:8000/api/usuarios/login/",
        formData,
        { headers: { "Content-Type": "application/json" } }
      );
      const data = res.data;
      localStorage.setItem("token", data.token);

      if (data.usuario.rol === "admin") navigate("/paneladmin");
      else if (data.usuario.rol === "empleado") navigate("/panelempleado");
      else navigate("/perfilcliente");
    } catch (err) {
      console.error("Error login:", err.response?.data || err.message);
      if (err.response?.status === 401) {
        setError("Usuario o contraseña incorrectos");
      } else {
        setError("Error al conectar con el servidor");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex justify-center items-center h-screen bg-gray-100">
      <div className="w-full max-w-md p-8 bg-white rounded-lg shadow-lg">
        <h2 className="text-2xl font-bold mb-6 text-center">Login</h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <input
            type="text"
            name="username"
            placeholder="Usuario"
            value={formData.username}
            onChange={handleChange}
            required
            className="w-full px-4 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
          />
          <input
            type="password"
            name="password"
            placeholder="Contraseña"
            value={formData.password}
            onChange={handleChange}
            required
            className="w-full px-4 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
          />
          <button
            type="submit"
            disabled={loading}
            className={`w-full py-2 rounded-md text-white ${
              loading
                ? "bg-green-300 cursor-not-allowed"
                : "bg-green-500 hover:bg-green-600"
            }`}
          >
            {loading ? "Ingresando..." : "Ingresar"}
          </button>
        </form>
        {error && <p className="text-red-500 mt-4 text-center">{error}</p>}

        {/* ✅ Enlace para recuperar contraseña */}
        <p
          className="text-center text-sm text-blue-500 mt-4 cursor-pointer hover:underline"
          onClick={() => navigate("/recuperar")}
        >
          ¿Olvidaste tu contraseña?
        </p>
      </div>
    </div>
  );
}
