/* Netflix Replica demo — fictional titles, generated SVG poster art (assets/posters/), no video, no auth. */
"use strict";

/* ---------- demo data (fictional) ---------- */
const ITEMS = [
  {id:1, title:"Paper Moon Heist", kind:"series", year:2026, rating:"TV-MA", duration:"2 Seasons", seasons:"2 Seasons", match:98, genres:["Crime","Drama","Thriller"], cast:["Demo Cast A","Demo Cast B"], synopsis:"A forged-painting crew plans one last impossible heist under a paper moon.", h1:"#7a1020", h2:"#e50914", featured:true},
  {id:2, title:"Midnight Archivist", kind:"series", year:2025, rating:"TV-14", duration:"3 Seasons", seasons:"3 Seasons", match:96, genres:["Sci-Fi","Mystery"], cast:["Demo Cast C"], synopsis:"A librarian who guards memories discovers a book that rewrites itself.", h1:"#12386b", h2:"#3b82c4"},
  {id:3, title:"The Last Ferry", kind:"movie", year:2026, rating:"PG-13", duration:"1h 58m", seasons:"Movie", match:95, genres:["Drama","Romance"], cast:["Demo Cast D","Demo Cast E"], synopsis:"Two strangers keep meeting on the final ferry of the season.", h1:"#4a2b6b", h2:"#9b59d0"},
  {id:4, title:"Harbor Lights", kind:"movie", year:2024, rating:"PG", duration:"1h 44m", seasons:"Movie", match:93, genres:["Comedy","Family"], cast:["Demo Cast F"], synopsis:"A lighthouse keeper and a runaway chef save the town festival.", h1:"#6b3a12", h2:"#d98a29"},
  {id:5, title:"Signal Lost", kind:"series", year:2026, rating:"TV-MA", duration:"1 Season", seasons:"1 Season", match:97, genres:["Thriller","Sci-Fi"], cast:["Demo Cast G","Demo Cast H"], synopsis:"A deep-space crew receives a distress call from itself.", h1:"#0f2438", h2:"#2e7fa6"},
  {id:6, title:"Monsoon Wedding Planners", kind:"movie", year:2025, rating:"PG-13", duration:"2h 07m", seasons:"Movie", match:91, genres:["Comedy","Romance"], cast:["Demo Cast I"], synopsis:"Rival wedding planners must share one rain-soaked venue.", h1:"#5c1230", h2:"#c2185b"},
  {id:7, title:"Cartographer of Small Towns", kind:"series", year:2024, rating:"TV-PG", duration:"2 Seasons", seasons:"2 Seasons", match:94, genres:["Drama"], cast:["Demo Cast J"], synopsis:"Every map she draws changes one small town — for better or worse.", h1:"#22304a", h2:"#5b7fa6"},
  {id:8, title:"Velocity Summer", kind:"movie", year:2026, rating:"PG-13", duration:"1h 51m", seasons:"Movie", match:90, genres:["Action","Drama"], cast:["Demo Cast K","Demo Cast L"], synopsis:"Street racers trade the finish line for a second chance.", h1:"#3d2c0d", h2:"#b8860b"},
  {id:9, title:"The Ninth Garden", kind:"series", year:2025, rating:"TV-14", duration:"2 Seasons", seasons:"2 Seasons", match:92, genres:["Fantasy","Drama"], cast:["Demo Cast M"], synopsis:"Eight gardens flourish. The ninth one moves at night.", h1:"#0f4a3a", h2:"#2ea37c"},
  {id:10, title:"Open Mic Empire", kind:"series", year:2026, rating:"TV-MA", duration:"1 Season", seasons:"1 Season", match:89, genres:["Comedy","Drama"], cast:["Demo Cast N","Demo Cast O"], synopsis:"Five comedians, one tiny club, zero safe jokes.", h1:"#4a3410", h2:"#c4902e"},
  {id:11, title:"Wintering", kind:"movie", year:2024, rating:"PG-13", duration:"2h 12m", seasons:"Movie", match:95, genres:["Drama","Adventure"], cast:["Demo Cast P"], synopsis:"A retired climber returns to the mountain that ended her career.", h1:"#1d3557", h2:"#7fb2d9"},
  {id:12, title:"Baker Street Bakery", kind:"movie", year:2025, rating:"PG", duration:"1h 39m", seasons:"Movie", match:88, genres:["Comedy","Family"], cast:["Demo Cast Q"], synopsis:"A detective baes it — bakes it — until the croissants confess.", h1:"#5a2d12", h2:"#e08a3c"},
  {id:13, title:"Dead Air", kind:"series", year:2026, rating:"TV-MA", duration:"1 Season", seasons:"1 Season", match:94, genres:["Horror","Mystery"], cast:["Demo Cast R"], synopsis:"A late-night radio host takes calls from listeners who died years ago.", h1:"#14201a", h2:"#3f7a52"},
  {id:14, title:"Grandmother's Gambit", kind:"series", year:2025, rating:"TV-PG", duration:"2 Seasons", seasons:"2 Seasons", match:96, genres:["Drama","Comedy"], cast:["Demo Cast S","Demo Cast T"], synopsis:"At 82, she enters the national chess championship. And keeps winning.", h1:"#3a2340", h2:"#a06bb4"},
  {id:15, title:"Ion & Oxide", kind:"movie", year:2026, rating:"PG-13", duration:"2h 01m", seasons:"Movie", match:90, genres:["Sci-Fi","Action"], cast:["Demo Cast U"], synopsis:"Two rival element-benders race to stabilise a collapsing reactor moon.", h1:"#102a3a", h2:"#29aba8"},
  {id:16, title:"The Quiet Judges", kind:"movie", year:2024, rating:"R", duration:"2h 18m", seasons:"Movie", match:93, genres:["Drama","Thriller"], cast:["Demo Cast V"], synopsis:"A courtroom drama told entirely through the jury's silence.", h1:"#2b2b2b", h2:"#6e6e6e"},
  {id:17, title:"Penny Arcade Hearts", kind:"series", year:2026, rating:"TV-14", duration:"1 Season", seasons:"1 Season", match:91, genres:["Romance","Comedy"], cast:["Demo Cast W"], synopsis:"High-score rivals fall for each other between tokens.", h1:"#5c1030", h2:"#e0508a"},
  {id:18, title:"Salt & Cinder", kind:"movie", year:2025, rating:"PG-13", duration:"1h 47m", seasons:"Movie", match:89, genres:["Adventure","Family"], cast:["Demo Cast X"], synopsis:"Siblings sail a burnt-out lighthouse to save their island.", h1:"#0e3a44", h2:"#2a9db8"},
  {id:19, title:"Committee of Crows", kind:"series", year:2025, rating:"TV-MA", duration:"3 Seasons", seasons:"3 Seasons", match:97, genres:["Crime","Drama"], cast:["Demo Cast Y","Demo Cast Z"], synopsis:"A housing committee with too many secrets and one murdered landlord.", h1:"#201a2e", h2:"#6a5ba8"},
  {id:20, title:"First Draft", kind:"movie", year:2026, rating:"PG-13", duration:"1h 55m", seasons:"Movie", match:92, genres:["Drama","Romance"], cast:["Demo Cast AA"], synopsis:"Two ghostwriters fall in love writing the same memoir.", h1:"#40301c", h2:"#c49a52"},
  {id:21, title:"Orbital", kind:"series", year:2024, rating:"TV-14", duration:"2 Seasons", seasons:"2 Seasons", match:95, genres:["Sci-Fi","Drama"], cast:["Demo Cast AB"], synopsis:"Life aboard a station that no country officially owns.", h1:"#0d2136", h2:"#4a7fb8"},
  {id:22, title:"Tiffin Tiff", kind:"movie", year:2025, rating:"PG", duration:"1h 36m", seasons:"Movie", match:87, genres:["Comedy","Family"], cast:["Demo Cast AC"], synopsis:"A lunch-box mix-up starts a neighbourhood food war.", h1:"#4a2c10", h2:"#d97e29"},
  {id:23, title:"The Understudy", kind:"series", year:2026, rating:"TV-MA", duration:"1 Season", seasons:"1 Season", match:93, genres:["Thriller","Drama"], cast:["Demo Cast AD"], synopsis:"The understudy knows every line — including the ones never spoken.", h1:"#2e1420", h2:"#9c3a5c"},
  {id:24, title:"Monsoon Mechanic", kind:"movie", year:2024, rating:"PG-13", duration:"1h 52m", seasons:"Movie", match:90, genres:["Action","Comedy"], cast:["Demo Cast AE"], synopsis:"A monsoon-soaked garage repairs cars, never hearts, somehow both.", h1:"#123332", h2:"#3aa68a"}
];
const CONTINUE_WATCHING = [{id:5,progress:62},{id:1,progress:24},{id:14,progress:81},{id:9,progress:45},{id:21,progress:12}];
const TOP10 = [1,5,19,2,13,8,3,10,15,6];
const FAQS = [
  ["What is this page?", "This is an unofficial educational replica. It recreates the look and feel of a streaming landing page and browse UI using plain HTML5, CSS3 and JavaScript, with fictional titles and locally generated SVG poster artwork."],
  ["How much does it cost?", "Nothing. There is no billing, no account and no real subscription — entering an email only unlocks the demo browse view in your browser tab."],
  ["Where can I watch?", "Anywhere this static page opens: desktop, tablet or phone browsers. Resize the window to see the responsive layout and card rows reflow."],
  ["How do I cancel?", "There is nothing to cancel. Close the tab, or use “Sign out of demo” in the browse view to return to the landing page. No data leaves your browser."],
  ["What can I watch on the demo?", "No real video plays. Play buttons are demo controls; cards open a detail sheet with fictional synopses, and “My List” is saved only in localStorage."],
  ["Is this affiliated with Netflix?", "No. This project is not affiliated with or endorsed by Netflix, Inc. Names are used only to describe the replica exercise."]
];
const I18N = {
  en:{heroHeading:"Unlimited movies, TV shows, and more", heroSub:"Watch anywhere. Cancel anytime.", ctaText:"Ready to watch? Enter your email to create or restart your membership.", getStarted:"Get Started", signIn:"Sign In", emailPh:"Email address"},
  es:{heroHeading:"Películas y programas ilimitados, y mucho más", heroSub:"Mira en cualquier lugar. Cancela cuando quieras.", ctaText:"¿Listo para mirar? Ingresa tu correo para crear o reiniciar tu membresía.", getStarted:"Comenzar", signIn:"Iniciar sesión", emailPh:"Correo electrónico"}
};

/* ---------- helpers ---------- */
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const byId = (id) => ITEMS.find(i => i.id === id);
const posterSrc = (item) => `assets/posters/poster-${String(item.id).padStart(2, "0")}.svg`;
const store = {
  get(k){ try { return JSON.parse(localStorage.getItem(k)); } catch(e){ return null; } },
  set(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
};
let myList = new Set(store.get("netflix-replica-mylist") || []);
let toastTimer = null;
function toast(msg){
  const t = $("#toast"); t.textContent = msg; t.hidden = false;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => { t.hidden = true; }, 3200);
}
function posterHTML(item){
  return `<img class="poster-img" src="${posterSrc(item)}" alt="" loading="lazy"><span class="poster-badge">${item.kind === "series" ? "SERIES" : "FILM"}</span><span class="poster-title">${item.title}</span>`;
}
function listBtnHTML(item){
  const added = myList.has(item.id);
  return `<button type="button" class="circle-btn list-toggle ${added ? "added" : ""}" data-list-id="${item.id}" aria-label="${added ? "Remove" : "Add"} ${item.title} ${added ? "from" : "to"} My List" aria-pressed="${added}">${added ? "✓" : "+"}</button>`;
}
function refreshListButtons(){
  $$(".list-toggle").forEach(b => {
    const id = +b.dataset.listId, added = myList.has(id);
    b.textContent = added ? "✓" : "+"; b.classList.toggle("added", added); b.setAttribute("aria-pressed", added);
  });
  const m = $("#modalListBtn");
  if (m && currentItem){ const a = myList.has(currentItem.id); m.textContent = a ? "✓" : "+"; m.classList.toggle("added", a); }
  renderMyListRow();
}
function toggleList(id){
  const item = byId(id);
  if (myList.has(id)){ myList.delete(id); toast(`Removed “${item.title}” from My List`); }
  else { myList.add(id); toast(`Added “${item.title}” to My List`); }
  store.set("netflix-replica-mylist", [...myList]);
  refreshListButtons();
}
function cardDetailsHTML(item, progress){
  return `<div class="card-details">
    <div class="card-details-actions">
      <button type="button" class="circle-btn card-play" data-open-id="${item.id}" aria-label="Play demo: ${item.title}">&#9654;</button>
      ${listBtnHTML(item)}
      <button type="button" class="circle-btn" data-open-id="${item.id}" aria-label="Details: ${item.title}">&#9432;</button>
    </div>
    <p class="card-meta"><span class="match">${item.match}% Match</span><span>${item.year}</span><span class="maturity">${item.rating}</span><span>${item.duration}</span></p>
    <p class="card-genres">${item.genres.join(" • ")}</p>
    ${typeof progress === "number" ? `<div class="progress-track" aria-hidden="true"><div class="progress-fill" style="width:${progress}%"></div></div>` : ""}
  </div>`;
}
function titleCard(item, progress){
  const el = document.createElement("article");
  el.className = "title-card"; el.tabIndex = 0; el.dataset.id = item.id;
  el.setAttribute("role","button");
  el.setAttribute("aria-label", `${item.title}, ${item.kind === "series" ? "series" : "movie"}, ${item.year}. Activate for details.`);
  el.innerHTML = `<div class="poster" style="--h1:${item.h1};--h2:${item.h2}">${posterHTML(item)}</div>${cardDetailsHTML(item, progress)}`;
  el.addEventListener("click", (e) => {
    const lt = e.target.closest(".list-toggle");
    if (lt){ toggleList(+lt.dataset.listId); return; }
    openModal(item);
  });
  el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); openModal(item); } });
  return el;
}
function top10Card(item, rank){
  const el = document.createElement("article");
  el.className = "top10-card"; el.tabIndex = 0; el.dataset.id = item.id;
  el.setAttribute("role","button"); el.setAttribute("aria-label", `Number ${rank}: ${item.title}. Activate for details.`);
  el.innerHTML = `<span class="top10-rank" aria-hidden="true">${rank}</span><div class="poster top10-poster" style="--h1:${item.h1};--h2:${item.h2}">${posterHTML(item)}</div>`;
  el.addEventListener("click", () => openModal(item));
  el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); openModal(item); } });
  return el;
}
function rowSection(id, title, build, overlapFirst){
  const sec = document.createElement("section");
  sec.className = "row-section"; sec.id = id;
  sec.setAttribute("aria-labelledby", `${id}-heading`);
  sec.innerHTML = `<h2 id="${id}-heading">${title}</h2>
    <div class="row-scroll-wrap">
      <button type="button" class="row-arrow prev" data-row="${id}" data-dir="-1" aria-label="Scroll ${title} left">&lsaquo;</button>
      <div class="row-scroll" id="${id}-scroll"></div>
      <button type="button" class="row-arrow next" data-row="${id}" data-dir="1" aria-label="Scroll ${title} right">&rsaquo;</button>
    </div>`;
  const scroller = sec.querySelector(".row-scroll");
  build(scroller);
  return sec;
}

/* ---------- landing: trending + FAQ ---------- */
function renderLandingTrending(){
  const ol = $("#trendingRow"); ol.innerHTML = "";
  TOP10.forEach((id, i) => {
    const item = byId(id);
    const li = document.createElement("li");
    li.className = "trending-item"; li.tabIndex = 0; li.setAttribute("role","button");
    li.setAttribute("aria-label", `Trending number ${i+1}: ${item.title}. Activate to preview.`);
    li.innerHTML = `<span class="trending-rank" aria-hidden="true">${i+1}</span><span class="poster trending-poster" style="--h1:${item.h1};--h2:${item.h2}">${posterHTML(item)}</span>`;
    const go = () => { enterBrowse(null, true); openModal(item); };
    li.addEventListener("click", go);
    li.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); go(); } });
    ol.appendChild(li);
  });
}
function renderFaqs(){
  const ul = $("#faqList"); ul.innerHTML = "";
  FAQS.forEach(([q,a]) => {
    const li = document.createElement("li"); li.className = "faq-item";
    li.innerHTML = `<h3><button type="button" class="faq-q" aria-expanded="false"><span>${q}</span><span class="faq-icon" aria-hidden="true">+</span></button></h3><div class="faq-a"><p>${a}</p></div>`;
    const btn = li.querySelector(".faq-q");
    btn.addEventListener("click", () => {
      const open = li.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
    ul.appendChild(li);
  });
}

/* ---------- browse rows ---------- */
let browseRendered = false;
function renderMyListRow(){
  const wrap = $("#browseRows"); if (!wrap || !browseRendered) return;
  const old = $("#mylist-row"); if (old) old.remove();
  if (!myList.size) return;
  const sec = rowSection("mylist-row", "My List", (scroller) => {
    [...myList].map(byId).filter(Boolean).forEach(item => scroller.appendChild(titleCard(item)));
  });
  wrap.prepend(sec); refreshListButtonsOnly();
}
function refreshListButtonsOnly(){
  $$(".list-toggle").forEach(b => {
    const id = +b.dataset.listId, added = myList.has(id);
    b.textContent = added ? "✓" : "+"; b.classList.toggle("added", added); b.setAttribute("aria-pressed", added);
  });
}
function renderBrowse(){
  const wrap = $("#browseRows"); wrap.innerHTML = "";
  const rows = [
    rowSection("continue-row", "Continue Watching", (s) => CONTINUE_WATCHING.forEach(c => s.appendChild(titleCard(byId(c.id), c.progress))), true),
    rowSection("top10-row", "Top 10 Titles Today", (s) => TOP10.forEach((id,i) => s.appendChild(top10Card(byId(id), i+1)))),
    rowSection("trending-row", "Trending Now", (s) => ITEMS.slice().sort((a,b)=>b.match-a.match).slice(0,12).forEach(i => s.appendChild(titleCard(i)))),
    rowSection("series-row", "TV Shows", (s) => ITEMS.filter(i=>i.kind==="series").forEach(i => s.appendChild(titleCard(i)))),
    rowSection("movies-row", "Movies", (s) => ITEMS.filter(i=>i.kind==="movie").forEach(i => s.appendChild(titleCard(i)))),
    rowSection("drama-row", "Award-Winning Dramas", (s) => ITEMS.filter(i=>i.genres.includes("Drama")).forEach(i => s.appendChild(titleCard(i)))),
    rowSection("comedy-row", "Comedies", (s) => ITEMS.filter(i=>i.genres.includes("Comedy")).forEach(i => s.appendChild(titleCard(i))))
  ];
  rows[0].classList.add("browse-rows-overlap");
  rows.forEach(r => wrap.appendChild(r));
  browseRendered = true;
  if (myList.size) renderMyListRow();
}
function setBillboard(item){
  $("#billboardBg").style.setProperty("--h1", item.h1);
  $("#billboardBg").style.setProperty("--h2", item.h2);
  const bi = $("#billboardImg");
  if (bi) bi.src = item.id === 1 ? "assets/hero-paper-moon.svg" : posterSrc(item);
  $("#billboardTitle").textContent = item.title;
  $("#billboardKind").textContent = item.kind === "series" ? "SERIES" : "FILM";
  $("#billboardMatch").textContent = `${item.match}% Match`;
  $("#billboardYear").textContent = item.year;
  $("#billboardRating").textContent = item.rating;
  $("#billboardDuration").textContent = item.duration;
  $("#billboardOverview").textContent = item.synopsis;
  $("#billboardBadge").textContent = item.rating;
  $("#billboardPlay").onclick = () => { enterBrowse(null, true, true); openModal(item); toast("Demo player — no video file in this replica."); };
  $("#billboardMore").onclick = () => openModal(item);
}

/* ---------- modal ---------- */
let currentItem = null, lastFocus = null;
function openModal(item){
  currentItem = item; lastFocus = document.activeElement;
  $("#modalBanner").style.setProperty("--h1", item.h1);
  $("#modalBanner").style.setProperty("--h2", item.h2);
  const mi = $("#modalImg"); if (mi) mi.src = posterSrc(item);
  $("#modalTitle").textContent = item.title;
  $("#modalMatch").textContent = `${item.match}% Match`;
  $("#modalYear").textContent = item.year;
  $("#modalRating").textContent = item.rating;
  $("#modalDuration").textContent = item.duration;
  $("#modalOverview").textContent = item.synopsis;
  $("#modalCast").textContent = item.cast.join(", ");
  $("#modalGenres").textContent = item.genres.join(", ");
  $("#demoPlayerNote").hidden = true;
  const m = $("#modalListBtn"); const a = myList.has(item.id);
  m.textContent = a ? "✓" : "+"; m.classList.toggle("added", a);
  m.setAttribute("aria-label", `${a ? "Remove" : "Add"} ${item.title} ${a ? "from" : "to"} My List`);
  $("#modalBackdrop").hidden = false;
  document.body.style.overflow = "hidden";
  $("#modalClose").focus();
}
function closeModal(){
  $("#modalBackdrop").hidden = true;
  document.body.style.overflow = "";
  if (lastFocus && lastFocus.focus) lastFocus.focus();
  currentItem = null;
}

/* ---------- view switching ---------- */
function enterBrowse(email, silent){
  $("#landingView").hidden = true;
  $("#browseView").hidden = false;
  if (!browseRendered) renderBrowse();
  setBillboard(byId(1));
  window.scrollTo({top:0});
  if (email && !silent) toast(`Welcome, demo viewer (${email}) — browse is fictional, no account was created.`);
  else if (!silent) toast("Demo sign-in — no account, no password, nothing sent anywhere.");
}
function exitBrowse(){
  $("#browseView").hidden = true;
  $("#landingView").hidden = false;
  $("#searchInput").value = ""; $("#searchResults").hidden = true; $("#browseRows").hidden = false;
  $$(".nav-link").forEach(b => b.classList.toggle("active", b.dataset.filter === "all"));
  window.scrollTo({top:0});
}
function showGrid(title, items){
  $("#searchResults").hidden = false; $("#browseRows").hidden = true;
  $("#searchHeading").textContent = title;
  const grid = $("#searchGrid"); grid.innerHTML = "";
  items.forEach(item => grid.appendChild(titleCard(item)));
  $("#searchEmpty").hidden = items.length > 0;
  window.scrollTo({top:0});
}
function showAllRows(){
  $("#searchResults").hidden = true; $("#browseRows").hidden = false;
  window.scrollTo({top:0});
}

/* ---------- forms ---------- */
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
function wireEmailForm(formId, inputId, msgId){
  const form = $(formId), input = $(inputId), msg = $(msgId);
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const v = input.value.trim();
    if (!v || v.length < 5 || v.length > 50 || !EMAIL_RE.test(v)){
      input.classList.add("invalid"); input.setAttribute("aria-invalid","true");
      msg.textContent = "Please enter a valid email address (demo only — not sent anywhere).";
      msg.classList.remove("ok"); input.focus(); return;
    }
    input.classList.remove("invalid"); input.removeAttribute("aria-invalid");
    msg.textContent = "Opening the demo browse view…"; msg.classList.add("ok");
    setTimeout(() => enterBrowse(v), 350);
  });
  input.addEventListener("input", () => { input.classList.remove("invalid"); msg.textContent = ""; });
}

/* ---------- init ---------- */
document.addEventListener("DOMContentLoaded", () => {
  renderLandingTrending();
  renderFaqs();
  wireEmailForm("#heroForm", "#heroEmail", "#heroFormMsg");
  wireEmailForm("#ctaForm", "#ctaEmail", "#ctaFormMsg");
  $("#signInBtn").addEventListener("click", () => enterBrowse(null));

  /* language (landing hero strings only) */
  $("#langSelect").addEventListener("change", (e) => {
    const d = I18N[e.target.value] || I18N.en;
    $("#heroHeading").textContent = d.heroHeading;
    $('[data-i18n="heroSub"]').textContent = d.heroSub;
    $$('[data-i18n="ctaText"]').forEach(el => el.textContent = d.ctaText);
    $$('[data-i18n="getStarted"]').forEach(el => el.textContent = d.getStarted);
    $("#signInBtn").textContent = d.signIn;
    $("#heroEmail").placeholder = d.emailPh; $("#ctaEmail").placeholder = d.emailPh;
    document.documentElement.lang = e.target.value;
  });

  /* carousel arrows (landing + browse rows, delegated) */
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-scroll-target],[data-row]");
    if (!b) return;
    const id = b.dataset.scrollTarget || `${b.dataset.row}-scroll`;
    const el = document.getElementById(id);
    if (el) el.scrollBy({left: (+b.dataset.dir) * Math.max(320, el.clientWidth * .8), behavior:"smooth"});
  });

  /* browse top nav */
  window.addEventListener("scroll", () => {
    $("#topnav")?.classList.toggle("solid", window.scrollY > 24);
  }, {passive:true});
  $$(".nav-link").forEach(btn => btn.addEventListener("click", () => {
    $$(".nav-link").forEach(b => b.classList.toggle("active", b === btn));
    $("#topnavLinks")?.classList.remove("open");
    const f = btn.dataset.filter;
    if (f === "all") showAllRows();
    else if (f === "series") showGrid("TV Shows", ITEMS.filter(i => i.kind === "series"));
    else if (f === "movie") showGrid("Movies", ITEMS.filter(i => i.kind === "movie"));
    else if (f === "mylist") showGrid("My List", [...myList].map(byId).filter(Boolean));
  }));
  $("#mobileMenuBtn")?.addEventListener("click", () => $("#topnavLinks")?.classList.toggle("open"));
  $("#browseLogo").addEventListener("click", (e) => { e.preventDefault(); showAllRows(); $$(".nav-link").forEach(b => b.classList.toggle("active", b.dataset.filter === "all")); });
  $(".bell")?.addEventListener("click", () => toast("Notifications are demo-only in this replica."));

  /* profile dropdown */
  const pBtn = $("#profileBtn"), pDrop = $("#profileDropdown");
  pBtn?.addEventListener("click", (e) => {
    e.stopPropagation();
    const open = pDrop.hidden; pDrop.hidden = !open; pBtn.setAttribute("aria-expanded", open);
  });
  document.addEventListener("click", (e) => {
    if (pDrop && !pDrop.hidden && !e.target.closest(".profile-menu-wrap")){
      pDrop.hidden = true; pBtn.setAttribute("aria-expanded","false");
    }
  });
  $("#signOutBtn")?.addEventListener("click", () => { pDrop.hidden = true; exitBrowse(); toast("Signed out of demo. Nothing was stored server-side."); });
  $("#backToLandingBtn")?.addEventListener("click", exitBrowse);

  /* search */
  $("#searchInput")?.addEventListener("input", (e) => {
    const q = e.target.value.trim().toLowerCase();
    if (!q){ showAllRows(); return; }
    const hits = ITEMS.filter(i => [i.title, i.kind, String(i.year), ...i.genres, ...i.cast].join(" ").toLowerCase().includes(q));
    showGrid(`Results for “${e.target.value.trim()}”`, hits);
  });

  /* modal */
  $("#modalClose").addEventListener("click", closeModal);
  $("#modalBackdrop").addEventListener("click", (e) => { if (e.target === e.currentTarget) closeModal(); });
  $("#modalListBtn").addEventListener("click", () => { if (currentItem) toggleList(currentItem.id); });
  $("#modalPlay").addEventListener("click", () => { $("#demoPlayerNote").hidden = false; });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape"){
      if (!$("#modalBackdrop").hidden) closeModal();
      if (pDrop && !pDrop.hidden){ pDrop.hidden = true; pBtn.setAttribute("aria-expanded","false"); }
    }
  });
});
