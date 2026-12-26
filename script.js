// Apollo Justice PT-BR. A página funciona sem este arquivo; ele só acrescenta as interações.
(() => {
  const REPO = "BruxoDeWitt1/apollo-justice-ptbr";

  // ---------------------------------------------------------------- tela de provas
  // As miniaturas usam a mesma imagem da figura: trocar o src no HTML já troca as duas.
  const provas = document.getElementById("provas");
  const figuras = [...provas.querySelectorAll(".prova")];
  const minis = document.createElement("div");
  minis.className = "minis";
  minis.setAttribute("role", "tablist");
  minis.setAttribute("aria-label", "O que foi traduzido");

  const botoes = figuras.map((figura, i) => {
    const botao = document.createElement("button");
    const img = document.createElement("img");
    const nome = document.createElement("span");
    img.src = figura.querySelector("img").getAttribute("src");
    img.alt = "";
    nome.textContent = figura.querySelector("h3").textContent;
    botao.type = "button";
    botao.id = `prova-aba-${i}`;
    botao.setAttribute("role", "tab");
    botao.setAttribute("aria-controls", `prova-${i}`);
    botao.append(img, nome);
    figura.id = `prova-${i}`;
    figura.setAttribute("role", "tabpanel");
    figura.setAttribute("aria-labelledby", botao.id);
    botao.addEventListener("click", () => escolher(i));
    return botao;
  });
  const escolher = (n) => botoes.forEach((botao, i) => {
    botao.setAttribute("aria-selected", String(i === n));
    botao.tabIndex = i === n ? 0 : -1;
    figuras[i].hidden = i !== n;
  });
  minis.addEventListener("keydown", (e) => {
    const passo = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (!passo) return;
    e.preventDefault();
    const n = (botoes.indexOf(document.activeElement) + passo + botoes.length) % botoes.length;
    escolher(n);
    botoes[n].focus();
  });
  minis.append(...botoes);
  provas.append(minis);
  escolher(0);

  // ---------------------------------------------------------------- versão, tamanho e data do último release
  // Se o GitHub não responder, fica o texto que está no HTML.
  const quando = (data) => {
    const rtf = new Intl.RelativeTimeFormat("pt-BR", { numeric: "auto" });
    const min = Math.round((Date.now() - data) / 60000);
    if (min < 60) return rtf.format(-min, "minute");
    if (min < 1440) return rtf.format(-Math.round(min / 60), "hour");
    const dias = Math.round(min / 1440);
    return dias < 60 ? rtf.format(-dias, "day") : rtf.format(-Math.round(dias / 30), "month");
  };
  fetch(`https://api.github.com/repos/${REPO}/releases/latest`)
    .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
    .then((release) => {
      const zip = release.assets.find((a) => a.name.endsWith(".zip"));
      if (!zip) return;
      const testes = /^v?0\./.test(release.tag_name) ? " (testes)" : "";
      const data = document.getElementById("ficha-data");
      document.getElementById("ficha-versao").textContent = release.tag_name.replace(/^v/, "") + testes;
      document.getElementById("ficha-tamanho").textContent = `${Math.round(zip.size / 1e6)} MB`;
      data.querySelector("dd").textContent = quando(new Date(zip.updated_at));
      data.hidden = false;
    })
    .catch(() => {});
})();
