import React, { useState, useEffect } from "react";
import axios from "axios";
import { LogOut, Users, Package, FileText } from "lucide-react";
import { useNavigate } from "react-router-dom";

export default function PanelAdmin() {
  const [seccion, setSeccion] = useState("usuarios");
  const [usuarios, setUsuarios] = useState([]);
  const [medicamentos, setMedicamentos] = useState([]);
  const [facturas, setFacturas] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    if (seccion === "usuarios") obtenerUsuarios();
    if (seccion === "inventario") obtenerMedicamentos();
    if (seccion === "facturas") obtenerFacturas();
  }, [seccion]);

  const obtenerUsuarios = async () => {
    try {
      const res = await axios.get("http://localhost:8000/api/usuarios/");
      setUsuarios(res.data);
    } catch (error) {
      console.error("Error al obtener usuarios:", error);
    }
  };

  const obtenerMedicamentos = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/api/inventario/medicamentos/");
      setMedicamentos(res.data);
    } catch (error) {
      console.error("Error al obtener medicamentos:", error);
    }
  };
  
const obtenerFacturas = async () => {
  try {
    const res = await axios.get("http://localhost:8000/api/facturacion/facturas/");
    setFacturas(res.data);
  } catch (error) {
    console.error("Error al obtener facturas:", error);
  }
};

  const cerrarSesion = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="flex min-h-screen bg-gray-100">
      {/* Sidebar */}
      <aside className="w-64 bg-blue-700 text-white flex flex-col p-4 space-y-6">
        <h1 className="text-2xl font-bold text-center mb-4">Panel Admin</h1>

        <nav className="flex flex-col space-y-3">
          <button
            onClick={() => setSeccion("usuarios")}
            className={`flex items-center gap-2 p-2 rounded hover:bg-blue-800 ${
              seccion === "usuarios" && "bg-blue-900"
            }`}
          >
            <Users size={20} /> Usuarios
          </button>

          <button
            onClick={() => setSeccion("inventario")}
            className={`flex items-center gap-2 p-2 rounded hover:bg-blue-800 ${
              seccion === "inventario" && "bg-blue-900"
            }`}
          >
            <Package size={20} /> Inventario
          </button>

          <button
            onClick={() => setSeccion("facturas")}
            className={`flex items-center gap-2 p-2 rounded hover:bg-blue-800 ${
              seccion === "facturas" && "bg-blue-900"
            }`}
          >
            <FileText size={20} /> Facturas
          </button>
        </nav>

        <button
          onClick={cerrarSesion}
          className="mt-auto flex items-center gap-2 p-2 rounded bg-red-600 hover:bg-red-700"
        >
          <LogOut size={20} /> Cerrar sesión
        </button>
      </aside>

      {/* Contenido */}
      <main className="flex-1 p-8">
        {seccion === "usuarios" && (
          <section>
            <h2 className="text-2xl font-bold mb-4">Usuarios registrados</h2>
            <table className="w-full bg-white rounded-lg shadow">
              <thead>
                <tr className="bg-blue-100">
                  <th className="p-2 text-left">ID</th>
                  <th className="p-2 text-left">Nombre</th>
                  <th className="p-2 text-left">Correo</th>
                  <th className="p-2 text-left">Rol</th>
                </tr>
              </thead>
              <tbody>
                {usuarios.map((u) => (
                  <tr key={u.id} className="border-b hover:bg-gray-50">
                    <td className="p-2">{u.id}</td>
                    <td className="p-2">{u.username}</td>
                    <td className="p-2">{u.email}</td>
                    <td className="p-2">{u.rol}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}

        {seccion === "inventario" && (
          <section>
            <h2 className="text-2xl font-bold mb-4">Inventario de Medicamentos</h2>
            <table className="w-full bg-white rounded-lg shadow">
              <thead>
                <tr className="bg-blue-100">
                  <th className="p-2 text-left">ID</th>
                  <th className="p-2 text-left">Nombre</th>
                  <th className="p-2 text-left">Precio</th>
                  <th className="p-2 text-left">Stock</th>
                  <th className="p-2 text-left">Vencimiento</th>
                </tr>
              </thead>
              <tbody>
                {medicamentos.map((m) => (
                  <tr key={m.id} className="border-b hover:bg-gray-50">
                    <td className="p-2">{m.id}</td>
                    <td className="p-2">{m.nombre}</td>
                    <td className="p-2">${m.precio_venta}</td>
                    <td className="p-2">{m.stock_actual}</td>
                    <td className="p-2">{m.fecha_vencimiento || "N/A"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}

        {seccion === "facturas" && (
          <section>
            <h2 className="text-2xl font-bold mb-4">Facturas emitidas</h2>
            <table className="w-full bg-white rounded-lg shadow">
              <thead>
                <tr className="bg-blue-100">
                  <th className="p-2 text-left">ID</th>
                  <th className="p-2 text-left">Cliente</th>
                  <th className="p-2 text-left">Fecha</th>
                  <th className="p-2 text-left">Total</th>
                  <th className="p-2 text-left">Método de pago</th>
                </tr>
              </thead>
              <tbody>
                {facturas.map((f) => (
                  <tr key={f.id} className="border-b hover:bg-gray-50">
                    <td className="p-2">{f.id}</td>
                    <td className="p-2">{f.cliente}</td>
                    <td className="p-2">{new Date(f.fecha_emision).toLocaleString()}</td>
                    <td className="p-2">${f.total}</td>
                    <td className="p-2">{f.metodo_pago}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}
      </main>
    </div>
  );
}
