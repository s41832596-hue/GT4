import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="GTA Edición Especial", page_icon="🚗", layout="centered")

# --- PERSONALIZA AQUÍ LOS NOMBRES ---
angel = "Mi Amor"
sofia = "Crack"
# ------------------------------------

st.markdown(f"<h2 style='text-align: center; color: #ff4b4b;'>🚗 GTA: MISIÓN PARA {(angel)} 🚗</h2>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center;'>Esquiva los autos de policía, recoge los corazones ❤️ y llega hasta <b>{tu_nombre}</b>.</p>", unsafe_allow_html=True)

# Juego 2D visual con controles táctiles para celular
juego_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  body {{ margin: 0; background: #111; display: flex; flex-direction: column; align-items: center; font-family: sans-serif; color: white; user-select: none; }}
  canvas {{ background: #2c2c2c; border: 3px solid #f39c12; border-radius: 10px; max-width: 100%; }}
  .hud {{ display: flex; justify-content: space-between; width: 320px; padding: 8px; font-size: 16px; font-weight: bold; }}
  .controles {{ display: grid; grid-template-columns: repeat(3, 75px); gap: 8px; margin-top: 12px; }}
  button {{ height: 60px; font-size: 24px; border-radius: 12px; border: none; background: #f39c12; color: #111; font-weight: bold; cursor: pointer; }}
  button:active {{ background: #e67e22; transform: scale(0.95); }}
</style>
</head>
<body>
  <div class="hud">
    <span id="puntos">❤️ Puntos: 0</span>
    <span id="estrellas">⭐ Búsqueda: 1</span>
  </div>
  <canvas id="game" width="320" height="360"></canvas>
  
  <div class="controles">
    <div></div>
    <button ontouchstart="mover(0,-15)" onclick="mover(0,-15)">⬆️</button>
    <div></div>
    <button ontouchstart="mover(-15,0)" onclick="mover(-15,0)">⬅️</button>
    <button ontouchstart="mover(0,15)" onclick="mover(0,15)">⬇️</button>
    <button ontouchstart="mover(15,0)" onclick="mover(15,0)">➡️</button>
  </div>

<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  let auto = {{ x: 145, y: 300, w: 26, h: 42 }};
  let meta = {{ x: Math.random()*260 + 20, y: 30, size: 28 }};
  let policias = [{{ x: 50, y: 120, vx: 2.5 }}, {{ x: 200, y: 210, vx: -3 }}];
  let puntos = 0;

  function mover(dx, dy) {{
    auto.x = Math.max(10, Math.min(284, auto.x + dx));
    auto.y = Math.max(10, Math.min(308, auto.y + dy));
  }}

  function loop() {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Líneas de la calle
    ctx.fillStyle = "#555";
    ctx.fillRect(156, 0, 8, 360);

    // Objetivo (Corazón / sofia)
    ctx.font = "26px Arial";
    ctx.fillText("❤️", meta.x, meta.y + 22);

    // Auto de angel
    ctx.fillStyle = "#e74c3c";
    ctx.fillRect(auto.x, auto.y, auto.w, auto.h);
    ctx.fillStyle = "#3498db";
    ctx.fillRect(auto.x + 4, auto.y + 8, 18, 10);

    // Patrullas
    policias.forEach(p => {{
      p.x += p.vx;
      if (p.x <= 10 || p.x >= 270) p.vx *= -1;
      ctx.fillStyle = "#ecf0f1";
      ctx.fillRect(p.x, p.y, 40, 22);
      ctx.fillStyle = "#2980b9";
      ctx.fillRect(p.x + 15, p.y + 4, 10, 14);

      // Choque con policía
      if (auto.x < p.x + 40 && auto.x + auto.w > p.x && auto.y < p.y + 22 && auto.y + auto.h > p.y) {{
        alert("🚨 ¡TE ATRAPÓ LA POLICÍA! Puntos finales: " + puntos);
        auto.x = 145; auto.y = 300; puntos = 0;
        document.getElementById("puntos").innerText = "❤️ Puntos: 0";
      }}
    }});

    // Llegar a la meta
    if (Math.abs(auto.x - meta.x) < 30 && Math.abs(auto.y - meta.y) < 30) {{
      puntos += 100;
      document.getElementById("puntos").innerText = "❤️ Puntos: " + puntos;
      document.getElementById("estrellas").innerText = "⭐ Búsqueda: " + Math.min(5, Math.floor(puntos/100) + 1);
      if (puntos >= 300) {{
        alert("🏆 ¡MISIÓN SUPERADA! Llegaste con {sofia} ❤️ Te amo!");
        puntos = 0;
      }}
      meta.x = Math.random()*250 + 20;
      meta.y = (meta.y < 150) ? 290 : 30;
    }}

    requestAnimationFrame(loop);
  }}
  loop();
</script>
</body>
</html>
"""

components.html(juego_html, height=530)

