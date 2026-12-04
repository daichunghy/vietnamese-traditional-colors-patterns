const galleryRoot = /\/gallery\/?$/.test(location.pathname) ? "../" : "./";
const asset = (path) => galleryRoot + path;
const $ = (selector) => document.querySelector(selector);
const escapeHTML = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
const collectTokens = (node, prefix = "") => {
  const found = [];
  if (!node || typeof node !== "object") return found;
  for (const [key, value] of Object.entries(node)) {
    if (key.startsWith("$")) continue;
    const name = prefix ? prefix + "." + key : key;
    if (value && typeof value === "object" && Object.prototype.hasOwnProperty.call(value, "$value")) found.push({name,token:value});
    else found.push(...collectTokens(value,name));
  }
  return found;
};
// Fold search terms only; the collection titles keep their Vietnamese spelling.
const normalizeSearch = (value) => value.normalize("NFD").replace(/\p{M}+/gu, "")
  .toLowerCase().replace(/đ/g, "d").trim().replace(/\s+/gu, " ");
const statusOf = (token) => token?.$extensions?.["vn.source"] || "unverified";
const hexOf = (token) => token?.$value?.hex || "#777777";
let groups = [];
let toastTimer;
const motifs = [
  {file:"lotus-tile.svg",title:"Lotus tile",vi:"Hoa sen",description:"A layered floral repeat for restrained editorial and surface applications.",kind:"SEAMLESS TILE"},
  {file:"waves-tile.svg",title:"Water waves",vi:"Sóng nước",description:"A repeating geometric wave in the ceramics palette.",kind:"SEAMLESS TILE"},
  {file:"clouds-tile.svg",title:"Stylized clouds",vi:"Mây cuộn",description:"A continuous cloud-scroll pattern for borders and quiet textures.",kind:"SEAMLESS TILE"},
  {file:"dongson-sun.svg",title:"Dong Son sun",vi:"Mặt trời Đông Sơn",description:"A drum-sun emblem. Preserve its ceremonial and archaeological context.",kind:"EMBLEM"},
  {file:"sawtooth-border.svg",title:"Sawtooth band",vi:"Răng cưa",description:"A border strip from the Dong Son bronze motif family.",kind:"BORDER STRIP"},
  {file:"lac-bird.svg",title:"Lac bird",vi:"Chim Lạc",description:"A contemporary vector interpretation. The historical identity remains debated.",kind:"MOTIF"}
];
async function fetchJSON(path){const response=await fetch(asset(path));if(!response.ok)throw new Error("Could not load "+path+" ("+response.status+")");return response.json();}
async function fetchText(path){const response=await fetch(asset(path));if(!response.ok)throw new Error("Could not load "+path+" ("+response.status+")");return response.text();}
function toast(message){const node=$("#toast");node.textContent=message;node.classList.add("show");clearTimeout(toastTimer);toastTimer=setTimeout(()=>node.classList.remove("show"),1800);}
async function copyText(value,message="Copied"){try{await navigator.clipboard.writeText(value);toast(message);}catch{const node=document.createElement("textarea");node.value=value;node.style.position="fixed";node.style.opacity="0";document.body.append(node);node.select();document.execCommand("copy");node.remove();toast(message);}}
function renderMotifs(){
  $("#motif-grid").innerHTML=motifs.map((motif)=>`<article class="motif-card"><div class="motif-preview"><img src="${escapeHTML(asset("patterns/"+motif.file))}" alt="${escapeHTML(motif.vi)} motif" loading="lazy"></div><div><h3 class="motif-title">${escapeHTML(motif.title)}</h3><p class="motif-description">${escapeHTML(motif.description)}</p><span class="motif-kind">${escapeHTML(motif.kind)}</span><a class="motif-download" href="${escapeHTML(asset("patterns/"+motif.file))}" download="${escapeHTML(motif.file)}">Download SVG ↓</a></div></article>`).join("");
}
function renderCard(group){
  const colors=group.colorTokens.slice(0,7).map(({token})=>`<i style="background:${escapeHTML(hexOf(token))}"></i>`).join("");
  const primary=group.colorTokens[0]?.token;
  return `<article class="group-card"><a class="card-open" href="tradition.html?group=${escapeHTML(group.slug)}" aria-label="Explore ${escapeHTML(group.name)}"><div class="card-image"><img src="${escapeHTML(asset(group.files.palette_card))}" alt="${escapeHTML(group.name)} palette" loading="lazy"><span class="card-number">${String(groups.indexOf(group)+1).padStart(2,"0")}</span></div><div class="card-body"><div class="card-topline"><span class="card-count">${group.colorCount} COLOUR REFERENCES</span><span class="status-pill">${escapeHTML(statusOf(primary))}</span></div><h3 class="card-name">${escapeHTML(group.name)}</h3><div class="color-strip">${colors}</div><div class="card-foot"><span>${escapeHTML(group.slug)}</span><b>Open study ↗</b></div></div></a></article>`;
}
function renderGroups(){
  const query=normalizeSearch($("#search").value);
  const source=$("#source").value;
  const filtered=groups.filter((group)=>{
    const statuses=group.colorTokens.map(({token})=>statusOf(token));
    return (!query||group.searchText.includes(query))&&(!source||statuses.includes(source));
  });
  $("#group-grid").innerHTML=filtered.length?filtered.map(renderCard).join():"";
  $("#empty-state").hidden=filtered.length!==0;
  $("#result-count").textContent=filtered.length+" / "+groups.length+" COLLECTIONS";
}
function renderSwatches(colors){
  if(!colors.length)return '<p class="notice">No color tokens are recorded for this collection.</p>';
  return '<div class="swatch-grid">'+colors.map(({name,token})=>{
    const ext=token.$extensions||{};
    const hex=hexOf(token);
    return `<button class="swatch-item" type="button" data-copy-value="${escapeHTML(hex)}" aria-label="Copy ${escapeHTML(ext["vn.name_vi"]||name)} ${escapeHTML(hex)}"><span class="swatch-chip" style="background:${escapeHTML(hex)}"></span><span><span class="swatch-name">${escapeHTML(ext["vn.name_vi"]||name)}</span><br><span class="swatch-hex">${escapeHTML(hex)} · ${escapeHTML(ext["vn.name_en"]||"")}</span></span><span class="swatch-origin">${escapeHTML(ext["vn.origin"]||"Material attribution not recorded")}</span><span class="swatch-status">${escapeHTML(statusOf(token))}</span></button>`;
  }).join("")+"</div>";
}
async function openGroup(slug){
  const group=groups.find((item)=>item.slug===slug);
  if(!group)return;
  const dialog=$("#detail-dialog");
  $("#dialog-content").innerHTML='<div class="loading-card">Loading palette and material notes…</div>';
  dialog.showModal();
  try{
    const css=await fetchText(group.files.tokens_css);
    const statuses={};
    group.colorTokens.forEach(({token})=>{const status=statusOf(token);statuses[status]=(statuses[status]||0)+1;});
    const statusLine=Object.entries(statuses).map(([key,value])=>`<span><b>${value}</b> ${escapeHTML(key)}</span>`).join("");
    $("#dialog-content").innerHTML=`<section class="detail-hero" style="--primary:${escapeHTML(hexOf(group.colorTokens[0]?.token))}"><div><p class="eyebrow">TRADITION / ${escapeHTML(group.slug.toUpperCase())}</p><h2 id="detail-title">${escapeHTML(group.name)}</h2><p>${group.colorCount} colour references · DTCG Format Module 2025.10</p></div><div class="detail-primary"><span>FIRST PALETTE TOKEN</span><strong>${escapeHTML(hexOf(group.colorTokens[0]?.token))}</strong></div></section><div class="detail-stats">${statusLine}</div><section class="detail-section"><h3>Palette and material notes</h3>${renderSwatches(group.colorTokens)}</section><section class="detail-section"><div class="code-head"><h3>CSS variables</h3><button class="copy-button" type="button" data-copy-css>Copy CSS ↗</button></div><pre class="code-block" id="group-css">${escapeHTML(css)}</pre></section><div class="notice">These hex values are digital approximations. Pigment and material-origin notes remain working attributions until a direct source supports the specific claim. Treat contemporary SVG motifs as inspired by the tradition, not as authentic artefacts or reproductions.</div><div class="detail-links"><a href="${escapeHTML(asset(group.files.guide))}" target="_blank" rel="noreferrer">Tradition guide ↗</a><a href="${escapeHTML(asset(group.files.tokens_json))}" target="_blank" rel="noreferrer">DTCG JSON ↗</a><a href="${escapeHTML(asset(group.files.tokens_css))}" target="_blank" rel="noreferrer">CSS file ↗</a><a href="https://github.com/daichunghy/vietnamese-traditional-colors-patterns/tree/main/patterns" target="_blank" rel="noreferrer">Motif assets ↗</a></div>`;
  }catch(error){$("#dialog-content").innerHTML=`<p class="notice">${escapeHTML(error.message)}</p>`;}
}
async function init(){
  try{
    const manifest=await fetchJSON("tokens/index.json");
    groups=await Promise.all(manifest.groups.map(async(group)=>{
      try{
        const [tokens,guide]=await Promise.all([fetchJSON(group.files.tokens_json),fetchText(group.files.guide)]);
        const colorTokens=collectTokens(tokens.color);
        const searchText=normalizeSearch([group.name,group.slug,guide,...colorTokens.flatMap(({name,token})=>[name,token.$extensions?.["vn.name_vi"],token.$extensions?.["vn.name_en"],token.$extensions?.["vn.origin"],token.$value?.hex])].join(" "));
        return {...group,tokens,colorTokens,colorCount:colorTokens.length,searchText};
      }catch(error){return {...group,colorTokens:[],colorCount:0,searchText:normalizeSearch(group.name+" "+group.slug),loadError:error.message};}
    }));
    $("#group-total").textContent=groups.length;
    $("#color-total").textContent=groups.reduce((sum,group)=>sum+group.colorCount,0).toLocaleString("en-US");
    $("#hero-motif").src=asset("patterns/dongson-sun.svg");
    renderMotifs();
    renderGroups();
    $("#search").addEventListener("input",renderGroups);
    $("#source").addEventListener("change",renderGroups);
  }catch(error){$("#group-grid").innerHTML=`<div class="loading-card">Could not load the archive: ${escapeHTML(error.message)}</div>`;}
}

$("#dialog-close").addEventListener("click",()=>$("#detail-dialog").close());
$("#detail-dialog").addEventListener("click",(event)=>{if(event.target===$("#detail-dialog"))$("#detail-dialog").close();});
$("#dialog-content").addEventListener("click",(event)=>{const copy=event.target.closest("[data-copy-value]");if(copy)copyText(copy.dataset.copyValue,"Hex copied");if(event.target.closest("[data-copy-css]"))copyText($("#group-css")?.textContent||"","CSS copied");});
init();
