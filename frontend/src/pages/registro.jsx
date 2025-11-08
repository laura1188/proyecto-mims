import React, { useState } from "react";
import { registerUsuario, loginUsuario } from "../api/usuario.api";
import { motion } from "framer-motion";
import { Pill, UserPlus } from "lucide-react";
import { useNavigate } from "react-router-dom";

export default function Registro() {
  const [formData, setFormData] = useState({
    username: "",
    email: "",
    password: "",
    nombre_completo: "",
    telefono: "",
    direccion: "",
  });
  const [mensaje, setMensaje] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e) =>
    setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      // 1️⃣ Registrar usuario
      const res = await registerUsuario(formData);
      setMensaje(res.data.message || "✅ Usuario registrado correctamente");

      // 2️⃣ Login automático con las mismas credenciales
      const loginData = { username: formData.username, password: formData.password };
      const data = await loginUsuario(loginData);

      // 3️⃣ Redirigir según rol
      if (data.usuario.rol === "admin") navigate("/paneladmin");
      else if (data.usuario.rol === "empleado") navigate("/panelempleado");
      else navigate("/perfilcliente");

      // Limpiar formulario
      setFormData({
        username: "",
        email: "",
        password: "",
        nombre_completo: "",
        telefono: "",
        direccion: "",
      });
    } catch (err) {
      if (err.response && err.response.data) {
        const errors = err.response.data;
        let errorMsg = "";
        for (let key in errors) {
          errorMsg += `${key}: ${errors[key].join(", ")}\n`;
        }
        setMensaje(errorMsg);
      } else {
        setMensaje("❌ Error al registrar usuario o iniciar sesión");
      }
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-sky-50 via-blue-100 to-green-50 relative overflow-hidden">
      {/* 💫 Fondo animado con burbujas medicinales */}
      <div className="absolute inset-0 overflow-hidden">
        {[...Array(10)].map((_, i) => (
          <motion.div
            key={i}
            className="absolute bg-blue-300/20 rounded-full"
            style={{
              width: Math.random() * 100 + 50,
              height: Math.random() * 100 + 50,
              left: Math.random() * 100 + "%",
              top: Math.random() * 100 + "%",
            }}
            animate={{ y: [0, -50, 0], opacity: [0.5, 1, 0.5] }}
            transition={{ duration: Math.random() * 6 + 4, repeat: Infinity, ease: "easeInOut" }}
          />
        ))}
      </div>

      {/* 🧾 Contenedor del formulario */}
      <motion.div
        initial={{ opacity: 0, y: -30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1 }}
        className="bg-white/80 backdrop-blur-xl shadow-2xl rounded-3xl p-8 w-full max-w-md relative z-10 border border-blue-100"
      >
        <div className="flex flex-col items-center mb-6">
          <Pill className="text-blue-600 mb-2" size={46} />
          <h2 className="text-3xl font-bold text-blue-800 tracking-tight">
            Registro de Usuario
          </h2>
          <p className="text-gray-600 text-sm mt-1">
            Crea tu cuenta para acceder a nuestra drogueria
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          {[
            { name: "username", placeholder: "Usuario" },
            { name: "email", placeholder: "Correo electrónico", type: "email" },
            { name: "password", placeholder: "Contraseña", type: "password" },
            { name: "nombre_completo", placeholder: "Nombre completo" },
            { name: "telefono", placeholder: "Teléfono" },
            { name: "direccion", placeholder: "Dirección" },
          ].map((field) => (
            <div key={field.name}>
              <input
                name={field.name}
                type={field.type || "text"}
                placeholder={field.placeholder}
                value={formData[field.name]}
                onChange={handleChange}
                required={["username", "email", "password"].includes(field.name)}
                className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-none transition-all bg-white/70"
              />
            </div>
          ))}

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 text-white font-semibold py-3 rounded-xl hover:bg-blue-700 hover:shadow-lg transition-all flex items-center justify-center gap-2"
          >
            <UserPlus size={20} />
            {loading ? "Procesando..." : "Registrarse"}
          </button>
        </form>

        {mensaje && (
          <motion.p
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className={`mt-5 text-center font-medium whitespace-pre-line ${
              mensaje.includes("✅") ? "text-green-600" : "text-red-600"
            }`}
          >
            {mensaje}
          </motion.p>
        )}
      </motion.div>
    </div>
  );
}
