import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

// Importa todos tus componentes de página
import Home from "./pages/home.jsx";
import CatalogoMedicamentos from "./pages/catalogo.jsx";
import Registro from "./pages/registro.jsx";
import Login from "./pages/login.jsx";
import PerfilCliente from "./pages/perfilCliente.jsx"; 
import PanelAdmin from "./pages/panelAdmin.jsx";
import EmpleadoDashboard from "./pages/empleadoDashboard.jsx";
import EnviarCorreoRecuperacion from "./pages/EnviarCorreoRecuperacion.jsx"; 
import CambiarPassword from "./pages/CambiarPassword.jsx"; 

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/home" element={<Home />} />
        <Route path="/catalogo" element={<CatalogoMedicamentos />} />
        <Route path="/registro" element={<Registro />} />
        <Route path="/login" element={<Login />} />
        <Route path="/perfilcliente" element={<PerfilCliente />} /> 
        <Route path="/paneladmin" element={<PanelAdmin />} /> 
        <Route path="/panelempleado" element={<EmpleadoDashboard />} /> 
        <Route path="/recuperar" element={<EnviarCorreoRecuperacion />} />
        <Route path="/cambiar-contrasena" element={<CambiarPassword />} />
      </Routes>
    </Router>
  );
}

export default App;
