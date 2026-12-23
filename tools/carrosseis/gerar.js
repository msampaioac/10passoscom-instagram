// Gera os slides de um carrossel do @10passoscom.
// Uso: node tools/carrosseis/gerar.js conteudo.js pasta_de_saida
// Regras e passo a passo: docs/PADRAO_CARROSSEIS.md
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');

function carregarPlaywright() {
  try { return require('playwright'); } catch (e) {
    return require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));
  }
}

const [entrada, saida] = process.argv.slice(2);
if (!entrada || !saida) { console.error('Uso: node gerar.js conteudo.js pasta_de_saida'); process.exit(1); }

const anton = fs.readFileSync(path.join(__dirname, 'Anton-Regular.ttf')).toString('base64');
const css = `
@font-face{font-family:Anton;src:url(data:font/ttf;base64,${anton})}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,Arial,sans-serif}
#s{position:relative;width:1080px;height:1350px;padding:190px 84px 170px;display:flex;flex-direction:column;justify-content:center}
.preto{background:#0E0F12;color:#F5F0E0}.branco{background:#fff;color:#0E0F12}
.wm{position:absolute;top:64px;left:0;right:0;text-align:center;font-weight:600;font-size:40px}
.preto .wm{color:rgba(245,240,224,.88)}.branco .wm{color:rgba(14,15,18,.72)}
.prog{position:absolute;left:84px;right:84px;bottom:76px;display:flex;gap:12px}
.prog i{flex:1;height:8px;border-radius:4px;background:rgba(14,15,18,.14)}
.preto .prog i{background:rgba(245,240,224,.2)}
.branco .prog i.on{background:#790909}.preto .prog i.on{background:#FFB600}
h1{font-weight:900;font-size:84px;line-height:1.17;letter-spacing:-.03em;text-wrap:balance}
h2{font-weight:900;font-size:72px;line-height:1.1;letter-spacing:-.028em;text-wrap:balance}
p{font-weight:500;font-size:50px;line-height:1.38;margin-top:36px;text-wrap:pretty}
b{font-weight:800}
.g{font-family:Anton;font-weight:400;line-height:1.12;letter-spacing:.01em}
.preto .d{color:#FFB600}.branco .d{color:#790909}
.nota{font-size:34px;line-height:1.4;color:rgba(14,15,18,.72);margin-top:40px}
.preto .nota{color:rgba(245,240,224,.8)}
.arr{display:flex;align-items:center;gap:24px;margin-top:64px;font-weight:700;font-size:40px}
.arr svg{width:92px;height:36px}
.lista{margin-top:52px;display:flex;flex-direction:column;gap:38px}
.lista div{display:flex;gap:30px;font-size:49px;line-height:1.34;font-weight:500}
.lista div:before{content:"";flex:none;width:52px;height:52px;border:6px solid #790909;border-radius:12px;margin-top:3px}
.preto .lista div:before{border-color:#FFB600}
.lista span{text-wrap:balance}
.num{counter-reset:n}.num div:before{counter-increment:n;content:counter(n);border:0;background:#790909;color:#fff;font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;width:60px;height:60px;margin-top:0}
.conta{margin-top:52px;border-top:5px solid #0E0F12}
.conta div{display:flex;justify-content:space-between;align-items:center;font-size:44px;font-weight:600;padding:28px 0;border-bottom:2px solid rgba(14,15,18,.18)}
.conta span:last-child{font-family:Anton;font-weight:400;font-size:62px;white-space:nowrap}
.conta .f{background:#FFB600;padding:28px 30px;margin:0 -30px;border:0;border-radius:0 0 14px 14px;font-weight:800}
.lem{margin-top:50px;display:flex;flex-direction:column;gap:26px}
.lem div{border-left:10px solid #FFB600;background:#F5F0E0;border-radius:0 18px 18px 0;padding:30px 36px;font-size:41px;line-height:1.32;font-weight:500}
.lem b{display:block;font-size:44px}
`;

// Peças prontas. O arquivo de conteúdo recebe todas elas.
const seta=`<div class="arr">Arraste para o lado<svg viewBox="0 0 92 36" fill="none" stroke="#FFB600" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18H86M70 4L86 18L70 32"/></svg></div>`;
const fim=(t,p)=>['preto',`<h1>${t}</h1><p>${p}</p><p style="margin-top:64px"><b class="d">Siga @10passoscom</b> para aprender gestão de um jeito simples.</p>`];
// Destaque da capa: texto, tamanho da letra e espaço acima (use 48 a 64 se houver acento na primeira linha).
const destaque = (t, z, m = 16) => `<div class="g d" style="font-size:${z}px;line-height:1.14;margin:${m}px 0 26px;white-space:nowrap">${t}</div>`;
const itens = (a, n) => `<div class="lista ${n || ''}">${a.map(x => `<div><span>${x}</span></div>`).join('')}</div>`;
const lista = a => itens(a);            // quadrados para marcar
const passos = a => itens(a, 'num');    // lista numerada
const blocos = a => `<div class="lem">${a.map(([t, x]) => `<div><b>${t}</b>${x}</div>`).join('')}</div>`;
const conta = a => `<div class="conta">${a.map(([t, x], k) => `<div class="${k == a.length - 1 ? 'f' : ''}"><span>${t}</span><span>${x}</span></div>`).join('')}</div>`;
const nota = t => `<p class="nota">${t}</p>`;
const livro = (png, t) => `<div style="display:flex;gap:40px;align-items:center"><img src="data:image/png;base64,${fs.readFileSync(png).toString('base64')}" style="width:180px;border-radius:8px"><p style="margin:0;font-size:46px">${t}</p></div>`;

const slides = require(path.resolve(entrada))({ seta, fim, destaque, lista, passos, blocos, conta, nota, livro });
const pagina = (fundo, html, i) => `<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>${css}</style><body><div id="s" class="${fundo}"><div class="wm">@10passoscom</div><main>${html}</main><div class="prog">${slides.map((_, k) => `<i class="${k <= i ? 'on' : ''}"></i>`).join('')}</div></div></body></html>`;

(async () => {
  if (slides.length < 5 || slides.length > 7) throw new Error(`São de 5 a 7 slides; este arquivo tem ${slides.length}.`);
  const navegador = await carregarPlaywright().chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const pg = await navegador.newPage({ viewport: { width: 1080, height: 1350 } });
  let avisos = 0;
  try {
    const temInter = await pg.evaluate(() => {
      const c = document.createElement('canvas').getContext('2d');
      const largura = f => { c.font = `900 80px ${f}`; return c.measureText('Gestão 123').width; };
      return largura('Inter,monospace') !== largura('monospace');
    });
    if (!temInter) throw new Error('Instale a fonte Inter (https://rsms.me/inter/) antes de gerar.');
    fs.mkdirSync(saida, { recursive: true });
    for (let i = 0; i < slides.length; i++) {
      await pg.setContent(pagina(...slides[i], i));
      await pg.evaluate(() => document.fonts.ready);
      const [topo, base, direita] = await pg.evaluate(() => {
        const m = document.querySelector('main'), q = m.getBoundingClientRect();
        let x = 0; m.querySelectorAll('*').forEach(e => x = Math.max(x, e.getBoundingClientRect().right));
        // Mede também o texto, que pode passar da caixa quando a linha não quebra.
        const r = document.createRange();
        m.querySelectorAll('.g').forEach(e => { r.selectNodeContents(e); x = Math.max(x, r.getBoundingClientRect().right); });
        return [q.top | 0, q.bottom | 0, x | 0];
      });
      const erro = topo < 150 || base > 1230 || direita > 1030;
      if (erro) avisos++;
      console.log(`slide_0${i + 1}: topo ${topo}, base ${base}, direita ${direita}${erro ? '  <<< fora da margem: diminua a letra ou o texto' : ''}`);
      await pg.screenshot({ path: path.join(saida, `slide_0${i + 1}.jpg`), type: 'jpeg', quality: 94 });
    }
  } finally { await navegador.close(); }
  if (avisos) process.exitCode = 1;
})().catch(e => { console.error(e.message); process.exitCode = 1; });
