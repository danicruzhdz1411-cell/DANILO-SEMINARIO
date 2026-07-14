import React, { useState, useEffect } from 'react';
const API_URL = "http://127.0.0.1:8000/api/productos/";
function App() {
  const [productos, setProducto] = useState([]);
  const [form, setForm] = useState({ 
    codigo: '', nombre: '', cantidad: 1, caducidad: '', precio:  
   '' 
  });

  const [editingId, setEditingId] = useState(null);
  const fetchProducto = async () => {
    try {
      const res = await fetch(API_URL);
      const data = await res.json();
      setProducto(data);
    } catch (err) {
      console.error("Error cargando inventario:", err);
    }
  };

  useEffect(() => { fetchProducto(); }, []);
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const handleSubmit = async (e) => {
    e.preventDefault();
    const method = editingId ? 'PUT' : 'POST';
    const url = editingId ? `${API_URL}${editingId}/` : API_URL;
    await fetch(url, {
      method: method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form)
    });

    setForm({ codigo: '', nombre: '', cantidad: 1, caducidad: '', precio:  '' });
    setEditingId(null);
    fetchProducto();
  };

  const handleEdit = (prod) => {
    setEditingId(prod.id);
    setForm({
      codigo: prod.codigo,
      nombre: prod.nombre,
      cantidad: prod.cantidad,
      caducidad: prod.caducidad,
      precio: prod.precio,
    });
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar este producto?")) {
      await fetch(`${API_URL}${id}/`, { method: 'DELETE' });
      fetchProducto();
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800 p-8">
      <header className="mb-8 border-b pb-4 flex justify-between items-center">
        <h1 className="text-3xl font-extrabold text-indigo-900">📦 StockMaster Pro</h1>
        <span className="text-sm bg-indigo-100 text-indigo-800 font-medium px-3 py-1 rounded-full">Base de 
Datos: Activa (XAMPP)</span>
      </header>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="bg-white p-6 rounded-xl shadow-md border border-slate-200">
          <h2 className="text-lg font-bold text-slate-700 mb-4">{editingId ? "Editar Producto" : 
"Registrar Nuevo Producto"}</h2>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Código </label>
              <input type="text" name="codigo" value={form.codigo} onChange={handleChange} className="w
full px-3 py-2 border rounded-lg" required />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Nombre del Producto</label>
              <input type="text" name="nombre" value={form.nombre} onChange={handleChange} className="w
full px-3 py-2 border rounded-lg" required />
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Precio Compra</label>
                <input type="number" name="precio_compra" value={form.precio_compra} 
onChange={handleChange} className="w-full px-3 py-2 border rounded-lg" required />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Cantidad del Producto</label>
                <input type="number" name="cantidad" value={form.cantidad} onChange={handleChange} 
className="w-full px-3 py-2 border rounded-lg" required />
              </div>
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Caducidad del Producto</label>
                <input type="number" name="caducidad" value={form.caducidad} onChange={handleChange} className="w
full px-3 py-2 border rounded-lg" required />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 
mb-1">Precio del Producto</label>
                <input type="number" name="precio" value={form.precio} onChange={handleChange} 
className="w-full px-3 py-2 border rounded-lg" required />
              </div>
            </div>
            <button type="submit" className="w-full bg-indigo-600 text-white font-bold py-2.5 px-4 
rounded-lg">
              {editingId ? "Actualizar Inventario" : "Agregar Al Inventario"}
            </button>
          </form>
        </div>
        <div className="lg:col-span-2 bg-white p-6 rounded-xl shadow-md border border-slate-200">
          <h2 className="text-lg font-bold text-slate-700 mb-4">Monitoreo de Existencias de Almacén</h2>
            <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-200 text-sm">
              <thead className="bg-slate-50">
                <tr>
                  <th className="px-4 py-3 text-left">Código</th>
                  <th className="px-4 py-3 text-left">Nombre</th>
                  <th className="px-4 py-3 text-right">Cantidad</th>
                  <th className="px-4 py-3 text-center">Caducidad</th>
                  <th className="px-4 py-3 text-center">Precio</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {productos.map(p => (
                  <tr key={p.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-mono text-xs text-indigo-600">{p.codigo}</td>
                    <td className="px-4 py-3 font-medium">{p.nombre}</td>
                    <td className="px-4 py-3 text-right font-semibold text-emerald-600">${p.cantidad}
</td>
                    <td className="px-4 py-3 text-center">
                      <span className={`px-2.5 py-1 rounded-md text-xs font-bold ${Number(p.precio) <= 
Number(p.caducidad) ? 'bg-red-100 text-red-700' : 'bg-slate-100 text-slate-800'}`}>
                        {p.precio} u.
                      </span>
                    </td>
                    <td className="px-4 py-3 text-center space-x-2">
                      <button onClick={() => handleEdit(p)} className="text-indigo-600 text-xs font
semibold">Editar</button>
                      <button onClick={() => handleDelete(p.id)} className="text-red-600 text-xs font
semibold">Eliminar</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}






















































