import streamlit as st
import streamlit.components.v1 as components
import glob

st.set_page_config(page_title="GTA Edición Especial", page_icon="🚗", layout="centered")

st.markdown("<h2 style='text-align: center; color: #ff4b4b; margin-bottom: 0;'>🚗 GTA: MISIÓN PARA ANGEL 🚗</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 14px;'>Esquiva a la policía, junta corazones ❤️ y llega hasta <b>Sofia</b>.</p>", unsafe_allow_html=True)

# --- RADIO DEL AUTO (Detecta automáticamente tu MP3) ---
st.markdown("<p style='text-align: center; margin-bottom: 4px; font-weight: bold;'>📻 Radio Los Santos - Dale Play:</p>", unsafe_allow_html=True)
archivos_mp3 = glob.glob("*.mp3")
if archivos_mp3:
    st.audio(archivos_mp3[0], format="audio/mp3", loop=True)
else:
    st.info("🎵 Sube un archivo .mp3 a GitHub para activar la radio.")

juego_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body { margin: 0; background: #111; display: flex; flex-direction: column; align-items: center; font-family: sans-serif; color: white; user-select: none; padding-bottom: 10px; }
  canvas { background: #2c2c2c; border: 3px solid #f39c12; border-radius: 10px; max-width: 100%; }
  .hud { display: flex; justify-content: space-between; width: 310px; padding: 6px; font-size: 15px; font-weight: bold; }
  .controles { display: grid; grid-template-columns: repeat(3, 80px); gap: 8px; margin-top: 10px; }
  button { height: 58px; font-size: 24px; border-radius: 12px; border: none; background: #f39c12; color: #111; font-weight: bold; cursor: pointer; touch-action: manipulation; }
  button:active { background: #e67e22; transform: scale(0.95); }
</style>
</head>
<body>
  <div class="hud">
    <span id="puntos">❤️ Puntos: 0</span>
    <span id="estrellas">⭐ Búsqueda: 1</span>
  </div>
  <canvas id="game" width="310" height="320"></canvas>
  
  <div class="controles">
    <div></div>
    <button ontouchstart="mover(0,-15); event.preventDefault();" onclick="mover(0,-15)">⬆️</button>
    <div></div>
    <button ontouchstart="mover(-15,0); event.preventDefault();" onclick="mover(-15,0)">⬅️</button>
    <button ontouchstart="mover(0,15); event.preventDefault();" onclick="mover(0,15)">⬇️</button>
    <button ontouchstart="mover(15,0); event.preventDefault();" onclick="mover(15,0)">➡️</button>
  </div>

<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  let auto = { x: 142, y: 265, w: 26, h: 42 };
  let meta = { x: Math.random()*240 + 20, y: 25, size: 28 };
  let policias = [{ x: 40, y: 100, vx: 2.5 }, { x: 190, y: 185, vx: -3 }];
  let puntos = 0;

  function mover(dx, dy) {
    auto.x = Math.max(10, Math.min(274, auto.x + dx));
    auto.y = Math.max(10, Math.min(268, auto.y + dy));
  }

  function loop() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    ctx.fillStyle = "#555";
    ctx.fillRect(151, 0, 8, 320);

    ctx.font = "26px Arial";
    ctx.fillText("❤️", meta.x, meta.y + 22);

    ctx.fillStyle = "#e74c3c";
    ctx.fillRect(auto.x, auto.y, auto.w, auto.h);
    ctx.fillStyle = "#3498db";
    ctx.fillRect(auto.x + 4, auto.y + 8, 18, 10);

    policias.forEach(p => {
      p.x += p.vx;
      if (p.x <= 10 || p.x >= 260) p.vx *= -1;
      ctx.fillStyle = "#ecf0f1";
      ctx.fillRect(p.x, p.y, 40, 22);
      ctx.fillStyle = "#2980b9";
      ctx.fillRect(p.x + 15, p.y + 4, 10, 14);

      if (auto.x < p.x + 40 && auto.x + auto.w > p.x && auto.y < p.y + 22 && auto.y + auto.h > p.y) {
        alert("🚨 ¡TE ATRAPÓ LA POLICÍA! Puntos finales: " + puntos);
        auto.x = 142; auto.y = 265; puntos = 0;
        document.getElementById("puntos").innerText = "❤️ Puntos: 0";
      }
    });

    if (Math.abs(auto.x - meta.x) < 30 && Math.abs(auto.y - meta.y) < 30) {
      puntos += 100;
      document.getElementById("puntos").innerText = "❤️ Puntos: " + puntos;
      document.getElementById("estrellas").innerText = "⭐ Búsqueda: " + Math.min(5, Math.floor(puntos/100) + 1);
      if (puntos >= 300) {
        alert("🏆 ¡MISIÓN SUPERADA! Llegaste con Sofia ❤️ Te amo!");
        puntos = 0;
      }
      meta.x = Math.random()*240 + 20;
      meta.y = (meta.y < 140) ? 255 : 25;
    }

    requestAnimationFrame(loop);
  }
  loop();
</script>
</body>
</html>
"""

components.html(juego_html, height=530)


