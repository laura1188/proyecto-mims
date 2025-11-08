import React, { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { Link } from "react-router-dom";
import axios from "axios";
import { Pill } from "lucide-react";

export default function Home() {
  const [productos, setProductos] = useState([]);

  // ✅ Conecta con Django REST API
  useEffect(() => {
    axios
    axios.get("http://127.0.0.1:8000/api/inventario/catalogo/")
      .then((res) => setProductos(res.data))
      .catch((err) =>
        console.error("Error al cargar medicamentos:", err)
      );
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100 text-center p-10">
      {/* Encabezado animado */}
      <motion.div
        initial={{ opacity: 0, y: -40 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1 }}
        className="flex flex-col items-center"
      >
        <Pill
          size={70}
          color="#2563EB"
          className="mb-4 animate-bounce drop-shadow-md"
        />
        <h1 className="text-4xl font-extrabold text-blue-800 mb-2 drop-shadow-sm">
          Bienvenido a la Droguería Salud Total 💊
        </h1>
        <p className="text-gray-700 text-lg mb-6 max-w-xl">
          Encuentra tus medicamentos y productos de salud de forma rápida, segura y moderna.
        </p>

        {/* Botones principales */}
        <div className="flex flex-wrap gap-4 justify-center mb-12">
          <Link
            to="/registro"
            className="bg-green-500 text-white px-6 py-3 rounded-xl hover:bg-green-600 transition-all shadow-md"
          >
            🧾 Registrarse
          </Link>
          <Link
            to="/login"
            className="bg-blue-500 text-white px-6 py-3 rounded-xl hover:bg-blue-600 transition-all shadow-md"
          >
            🔑 Iniciar Sesión
          </Link>
        </div>
      </motion.div>

      {/* Sección de medicamentos */}
      <motion.div
        className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-8 max-w-6xl mx-auto"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.8, duration: 1 }}
      >
        {productos.length > 0 ? (
          productos.map((p) => (
            <motion.div
              key={p.id}
              whileHover={{ scale: 1.05, rotate: 0.5 }}
              className="bg-white shadow-lg rounded-2xl p-6 border border-gray-100 hover:shadow-2xl transition-all"
            >
              <img
                src={p.imagen_url || "/placeholder.png"}
                alt={p.nombre}
                className="w-full h-48 object-contain mb-4 rounded-lg transition-transform hover:scale-105"
              />
              <h2 className="text-xl font-semibold text-gray-800">{p.nombre}</h2>
              <p className="text-gray-500 text-sm mt-1">{p.descripcion}</p>
              <p className="mt-3 text-lg font-bold text-blue-600">
                ${p.precio?.toLocaleString("es-CO")}
              </p>
            </motion.div>
          ))
        ) : (
          <p className="text-gray-600 text-lg col-span-3">
            Cargando medicamentos...
          </p>
        )}
      </motion.div>
    </div>
  );
}
