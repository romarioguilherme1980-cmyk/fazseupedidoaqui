from http.server import BaseHTTPRequestHandler, HTTPServer


HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Carla Bordado</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Poppins:wght@400;500;600;700&display=swap');

    :root {
      --pink-strong: #ff4fa0;
      --pink-main: #ff78b4;
      --pink-soft: #ffd1e6;
      --pink-bg: linear-gradient(180deg, #ffc5df 0%, #ffedf5 48%, #fff8fb 100%);
      --rose-dark: #872657;
      --rose-text: #5d2142;
      --card-bg: rgba(255, 255, 255, 0.88);
      --shadow: 0 24px 60px rgba(173, 49, 103, 0.22);
      --whatsapp: #25d366;
      --whatsapp-dark: #169c4d;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      min-height: 100vh;
      overflow-x: hidden;
      font-family: 'Poppins', sans-serif;
      color: var(--rose-text);
      background: var(--pink-bg);
      position: relative;
    }

    .flower-rain {
      position: fixed;
      inset: 0;
      pointer-events: none;
      overflow: hidden;
      z-index: 0;
    }

    .flower {
      position: absolute;
      top: -10vh;
      font-size: clamp(20px, 2.6vw, 34px);
      opacity: 0.82;
      animation: fall linear infinite;
      filter: drop-shadow(0 8px 12px rgba(188, 62, 120, 0.14));
    }

    @keyframes fall {
      0% {
        transform: translate3d(0, -12vh, 0) rotate(0deg) scale(0.9);
      }
      100% {
        transform: translate3d(var(--drift), 120vh, 0) rotate(360deg) scale(1.08);
      }
    }

    .page {
      position: relative;
      z-index: 1;
      width: min(1120px, calc(100% - 32px));
      margin: 0 auto;
      padding: 40px 0 56px;
    }

    .hero {
      display: grid;
      grid-template-columns: 1.15fr 0.95fr;
      gap: 28px;
      align-items: stretch;
    }

    .hero-card,
    .form-card,
    .info-card {
      background: var(--card-bg);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.72);
      border-radius: 28px;
      box-shadow: var(--shadow);
    }

    .hero-card {
      padding: 42px;
      position: relative;
      overflow: hidden;
    }

    .hero-card::before {
      content: "";
      position: absolute;
      width: 220px;
      height: 220px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(255, 120, 180, 0.35) 0%, rgba(255, 120, 180, 0) 70%);
      top: -80px;
      right: -70px;
    }

    .eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 10px 16px;
      border-radius: 999px;
      background: rgba(255, 121, 177, 0.12);
      color: var(--pink-strong);
      font-size: 0.92rem;
      font-weight: 700;
      letter-spacing: 0.03em;
      margin-bottom: 18px;
    }

    h1 {
      font-family: 'Playfair Display', serif;
      font-size: clamp(2.8rem, 6vw, 5rem);
      line-height: 0.95;
      color: var(--rose-dark);
      margin-bottom: 16px;
    }

    .hero-subtitle {
      font-size: 1.08rem;
      line-height: 1.7;
      max-width: 540px;
      margin-bottom: 26px;
    }

    .benefits {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 26px;
    }

    .benefit {
      padding: 12px 16px;
      border-radius: 18px;
      background: rgba(255, 255, 255, 0.8);
      border: 1px solid rgba(255, 141, 189, 0.3);
      font-weight: 600;
      box-shadow: 0 12px 24px rgba(173, 49, 103, 0.08);
    }

    .cta-row {
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
    }

    .button {
      border: none;
      border-radius: 18px;
      padding: 15px 24px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      position: relative;
      overflow: hidden;
    }

    .button::after {
      content: "";
      position: absolute;
      inset: auto auto -120% -20%;
      width: 140%;
      height: 180%;
      background: linear-gradient(120deg, transparent 30%, rgba(255, 255, 255, 0.35) 50%, transparent 70%);
      transform: rotate(8deg);
      transition: transform 0.5s ease;
    }

    .button:hover {
      transform: translateY(-3px) scale(1.02);
      box-shadow: 0 18px 34px rgba(173, 49, 103, 0.22);
    }

    .button:hover::after {
      transform: translateY(-140px) rotate(8deg);
    }

    .button:active {
      transform: translateY(0) scale(0.99);
    }

    .button-primary {
      background: linear-gradient(135deg, #ff4fa0, #ff85c0);
      color: white;
    }

    .button-secondary {
      background: rgba(255, 255, 255, 0.78);
      color: var(--rose-dark);
      border: 1px solid rgba(255, 121, 177, 0.24);
    }

    .form-card {
      padding: 30px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    .form-header h2,
    .catalog h2 {
      font-family: 'Playfair Display', serif;
      color: var(--rose-dark);
      font-size: clamp(1.8rem, 3vw, 2.4rem);
      margin-bottom: 8px;
    }

    .form-header p {
      line-height: 1.6;
    }

    label {
      display: block;
      font-size: 0.92rem;
      font-weight: 700;
      margin-bottom: 8px;
      color: #7a2a55;
    }

    input,
    select {
      width: 100%;
      border: 1px solid rgba(255, 121, 177, 0.28);
      border-radius: 16px;
      padding: 14px 16px;
      font-size: 1rem;
      font-family: inherit;
      color: var(--rose-text);
      background: rgba(255, 255, 255, 0.94);
      outline: none;
      transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease;
    }

    input:focus,
    select:focus {
      border-color: var(--pink-strong);
      box-shadow: 0 0 0 4px rgba(255, 79, 160, 0.12);
      transform: translateY(-1px);
    }

    .summary {
      background: linear-gradient(135deg, rgba(255, 120, 180, 0.14), rgba(255, 232, 242, 0.88));
      border: 1px solid rgba(255, 105, 170, 0.18);
      border-radius: 22px;
      padding: 18px;
      display: grid;
      gap: 10px;
    }

    .summary-row {
      display: flex;
      justify-content: space-between;
      gap: 18px;
      font-size: 0.98rem;
    }

    .summary strong {
      color: var(--rose-dark);
    }

    .price-total {
      font-size: 1.7rem;
      color: var(--pink-strong);
      font-weight: 800;
    }

    .whatsapp-button {
      background: linear-gradient(135deg, var(--whatsapp), #56de89);
      color: white;
      width: 100%;
      padding: 16px 22px;
    }

    .catalog {
      margin-top: 28px;
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 18px;
    }

    .info-card {
      padding: 24px;
      position: relative;
      overflow: hidden;
      min-height: 220px;
    }

    .info-card::before {
      content: "✿";
      position: absolute;
      right: 18px;
      bottom: 6px;
      font-size: 4.8rem;
      color: rgba(255, 79, 160, 0.11);
    }

    .info-card h3 {
      font-family: 'Playfair Display', serif;
      font-size: 1.55rem;
      color: var(--rose-dark);
      margin-bottom: 12px;
    }

    .measure {
      display: inline-flex;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(255, 121, 177, 0.12);
      color: var(--pink-strong);
      font-weight: 700;
      margin-bottom: 14px;
    }

    .description {
      line-height: 1.7;
      margin-bottom: 16px;
    }

    .price-tag {
      display: inline-flex;
      padding: 10px 14px;
      border-radius: 14px;
      background: linear-gradient(135deg, #ff5ca6, #ff89c2);
      color: white;
      font-weight: 700;
      box-shadow: 0 12px 24px rgba(173, 49, 103, 0.18);
    }

    .note {
      margin-top: 28px;
      text-align: center;
      font-size: 0.98rem;
      color: #884466;
      font-weight: 500;
    }

    @media (max-width: 940px) {
      .hero {
        grid-template-columns: 1fr;
      }

      .catalog {
        grid-template-columns: 1fr;
      }

      .hero-card,
      .form-card {
        padding: 26px;
      }
    }

    @media (max-width: 560px) {
      .page {
        width: min(100% - 20px, 1120px);
        padding-top: 18px;
      }

      h1 {
        font-size: 2.4rem;
      }

      .summary-row {
        flex-direction: column;
        gap: 4px;
      }

      .button,
      .whatsapp-button {
        width: 100%;
      }
    }
  </style>
</head>
<body>
  <div class="flower-rain" aria-hidden="true" id="flowerRain"></div>

  <main class="page">
    <section class="hero">
      <div class="hero-card">
        <div class="eyebrow">Bordado incluso em todas as toalhas</div>
        <h1>Carla Bordado</h1>
        <p class="hero-subtitle">
          Toalhas bordadas com carinho para deixar seu pedido ainda mais especial.
          Escolha o modelo, informe a quantidade e envie seu pedido pelo WhatsApp já com a mensagem pronta para personalização.
        </p>
        <div class="benefits">
          <div class="benefit">Fundo rosa delicado</div>
          <div class="benefit">Pedido rápido</div>
          <div class="benefit">Mensagem automática</div>
        </div>
        <div class="cta-row">
          <a href="#pedido" class="button button-primary">Montar pedido</a>
          <a href="https://wa.me/5599984178717" target="_blank" rel="noopener noreferrer" class="button button-secondary">Chamar no WhatsApp</a>
        </div>
      </div>

      <div class="form-card" id="pedido">
        <div class="form-header">
          <h2>Faça seu pedido</h2>
          <p>Preencha os dados abaixo para calcular o valor e abrir o WhatsApp com tudo pronto.</p>
        </div>

        <div>
          <label for="clientName">Nome do cliente</label>
          <input id="clientName" type="text" placeholder="Digite seu nome">
        </div>

        <div>
          <label for="towelType">Escolha a toalha</label>
          <select id="towelType">
            <option value="toalha pequena" data-size="144x144" data-price="40">Toalha pequena - 144x144 - R$ 40</option>
            <option value="toalha de rosto" data-size="200x200" data-price="60">Toalha de rosto - 200x200 - R$ 60</option>
            <option value="toalha de banho" data-size="240x280" data-price="130">Toalha de banho - 240x280 - R$ 130</option>
          </select>
        </div>

        <div>
          <label for="quantity">Quantidade</label>
          <input id="quantity" type="number" min="1" value="1">
        </div>

        <div class="summary">
          <div class="summary-row">
            <span>Medida</span>
            <strong id="summarySize">144x144</strong>
          </div>
          <div class="summary-row">
            <span>Valor unitário</span>
            <strong id="summaryUnit">R$ 40,00</strong>
          </div>
          <div class="summary-row">
            <span>Quantidade</span>
            <strong id="summaryQty">1</strong>
          </div>
          <div class="summary-row">
            <span>Valor total</span>
            <strong class="price-total" id="summaryTotal">R$ 40,00</strong>
          </div>
        </div>

        <button class="button whatsapp-button" id="whatsappButton" type="button">
          Enviar pedido no WhatsApp
        </button>
      </div>
    </section>

    <section class="catalog">
      <article class="info-card">
        <h3>Toalha pequena</h3>
        <span class="measure">144x144</span>
        <p class="description">Ideal para pedidos delicados e personalizados. O bordado já está incluso no valor.</p>
        <span class="price-tag">R$ 40,00</span>
      </article>

      <article class="info-card">
        <h3>Toalha de rosto</h3>
        <span class="measure">200x200</span>
        <p class="description">Uma opção charmosa para presentear ou montar kits personalizados com acabamento bordado.</p>
        <span class="price-tag">R$ 60,00</span>
      </article>

      <article class="info-card">
        <h3>Toalha de banho</h3>
        <span class="measure">240x280</span>
        <p class="description">Modelo maior para quem quer mais destaque. O bordado também já vai incluso.</p>
        <span class="price-tag">R$ 130,00</span>
      </article>
    </section>

    <p class="note">Todos os valores acima já incluem o bordado. Depois do resumo do pedido, a mensagem no WhatsApp termina com: "quero personalizar".</p>
  </main>

  <script>
    const flowerRain = document.getElementById('flowerRain');
    const flowers = ['🌸', '🌺', '🌷', '💮'];

    for (let i = 0; i < 24; i += 1) {
      const item = document.createElement('span');
      item.className = 'flower';
      item.textContent = flowers[i % flowers.length];
      item.style.left = `${Math.random() * 100}%`;
      item.style.animationDuration = `${8 + Math.random() * 9}s`;
      item.style.animationDelay = `${Math.random() * 6}s`;
      item.style.setProperty('--drift', `${-60 + Math.random() * 120}px`);
      item.style.opacity = `${0.55 + Math.random() * 0.35}`;
      flowerRain.appendChild(item);
    }

    const towelType = document.getElementById('towelType');
    const quantity = document.getElementById('quantity');
    const clientName = document.getElementById('clientName');
    const summarySize = document.getElementById('summarySize');
    const summaryUnit = document.getElementById('summaryUnit');
    const summaryQty = document.getElementById('summaryQty');
    const summaryTotal = document.getElementById('summaryTotal');
    const whatsappButton = document.getElementById('whatsappButton');

    function formatBRL(value) {
      return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
      }).format(value);
    }

    function getSelectedData() {
      const selected = towelType.options[towelType.selectedIndex];
      const towelName = selected.value;
      const size = selected.dataset.size;
      const unitPrice = Number(selected.dataset.price);
      const qty = Math.max(1, Number(quantity.value) || 1);
      return { towelName, size, unitPrice, qty, total: unitPrice * qty };
    }

    function updateSummary() {
      const data = getSelectedData();
      quantity.value = data.qty;
      summarySize.textContent = data.size;
      summaryUnit.textContent = formatBRL(data.unitPrice);
      summaryQty.textContent = data.qty;
      summaryTotal.textContent = formatBRL(data.total);
    }

    function openWhatsApp() {
      const data = getSelectedData();
      const customer = clientName.value.trim() || 'Cliente';
      const message = [
        `Olá, meu nome é ${customer}.`,
        `Quero pedir ${data.qty} ${data.qty > 1 ? 'unidades' : 'unidade'} de ${data.towelName} (${data.size}).`,
        `Valor total: ${formatBRL(data.total)}.`,
        'Quero personalizar.'
      ].join(' ');

      const url = `https://wa.me/5599984178717?text=${encodeURIComponent(message)}`;
      window.open(url, '_blank');
    }

    towelType.addEventListener('change', updateSummary);
    quantity.addEventListener('input', updateSummary);
    whatsappButton.addEventListener('click', openWhatsApp);

    updateSummary();
  </script>
</body>
</html>
"""


class StoreHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

    def log_message(self, format, *args):
        return


def run():
    host = "127.0.0.1"
    port = 8000
    server = HTTPServer((host, port), StoreHandler)
    print(f"Loja Carla Bordado no ar em http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()