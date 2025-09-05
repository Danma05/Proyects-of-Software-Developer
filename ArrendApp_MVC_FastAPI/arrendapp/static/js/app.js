async function loadViviendas() {
  const onlyAvailable = document.getElementById("chkDisponibles").checked;
  const ciudad = document.getElementById("txtCiudad").value.trim();
  const params = new URLSearchParams();
  if (onlyAvailable) params.append("solo_disponibles", "true");
  if (ciudad) params.append("ciudad", ciudad);
  const res = await fetch(`/api/viviendas?${params.toString()}`);
  const data = await res.json();
  const tbody = document.getElementById("viviendasBody");
  tbody.innerHTML = "";
  data.forEach(v => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${v.id}</td>
      <td>${v.titulo}</td>
      <td>${v.ciudad}</td>
      <td>$ ${v.precio_mensual.toLocaleString()}</td>
      <td>${v.habitaciones}</td>
      <td>${v.banos}</td>
      <td><span class="badge ${v.disponible ? "ok" : "no"}">${v.disponible ? "Disponible" : "Arrendada"}</span></td>
    `;
    tbody.appendChild(tr);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("btnBuscar").addEventListener("click", loadViviendas);
  document.getElementById("chkDisponibles").addEventListener("change", loadViviendas);
  loadViviendas();
});
