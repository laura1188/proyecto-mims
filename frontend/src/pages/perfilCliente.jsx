import React, { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import "./PerfilCliente.css";

function PerfilCliente() {
  const [facturas, setFacturas] = useState([]);
  const [usuario, setUsuario] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchPerfil = async () => {
      try {
        const token = localStorage.getItem("token");
        const config = {
          headers: { Authorization: `Bearer ${token}` },
        };

        // Obtener datos del usuario
        const perfilRes = await axios.get(
          "http://localhost:8000/api/usuarios/perfil/",
          config
        );
        setUsuario(perfilRes.data);

        // Obtener historial de facturas
        const facturasRes = await axios.get(
          "http://localhost:8000/api/facturas/historial/",
          config
        );
        setFacturas(facturasRes.data);

        setLoading(false);
      } catch (error) {
        console.error("Error al cargar datos:", error);
        navigate("/login");
      }
    };

    fetchPerfil();
  }, [navigate]);

  if (loading) {
    return <p className="loading">Cargando perfil...</p>;
  }

  return (
    <div className="perfil-container">
      <div className="perfil-card">
        <h2 className="perfil-title">Perfil del Cliente</h2>

        <div className="perfil-info">
          <p>
            <strong>Usuario:</strong> {usuario.username}
          </p>
          <p>
            <strong>Correo:</strong> {usuario.email}
          </p>
          <p>
            <strong>Rol:</strong> {usuario.rol}
          </p>
          {usuario.nombre_completo && (
            <p>
              <strong>Nombre Completo:</strong> {usuario.nombre_completo}
            </p>
          )}
          {usuario.telefono && (
            <p>
              <strong>Teléfono:</strong> {usuario.telefono}
            </p>
          )}
          {usuario.direccion && (
            <p>
              <strong>Dirección:</strong> {usuario.direccion}
            </p>
          )}
        </div>

        <h3 className="perfil-subtitle">Historial de Compras</h3>
        {facturas.length === 0 ? (
          <p>No tienes facturas registradas.</p>
        ) : (
          facturas.map((factura) => (
            <div key={factura.id} className="factura-item">
              <p>
                <strong>Factura N°:</strong> {factura.id}
              </p>
              <p>
                <strong>Fecha:</strong>{" "}
                {new Date(factura.fecha_emision).toLocaleString()}
              </p>
              <p>
                <strong>Método de Pago:</strong> {factura.metodo_pago}
              </p>
              <p>
                <strong>Total:</strong> ${factura.total.toFixed(2)}
              </p>

              <h4>Detalles:</h4>
              {factura.detalles.length === 0 ? (
                <p>No hay detalles registrados.</p>
              ) : (
                <ul>
                  {factura.detalles.map((detalle) => (
                    <li key={detalle.id}>
                      {detalle.medicamento_nombre} — {detalle.cantidad} unds — $
                      {detalle.subtotal.toFixed(2)}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          ))
        )}

        <div className="perfil-buttons">
          <button
            onClick={() => navigate("/catalogo")}
            className="btn btn-primary"
          >
            Volver al Catálogo
          </button>
          <button
            onClick={() => navigate("/home")}
            className="btn btn-secondary"
          >
            Ir al Inicio
          </button>
        </div>
      </div>
    </div>
  );
}

export default PerfilCliente;
