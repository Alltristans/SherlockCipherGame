// Sherlock Cipher Web - Vanilla TS-esque JS (no build). If you want TSX/React, see comments below.
// This file implements: data model, Playfair cipher, UI state, and interactions.

/* --------------------------------- Data ---------------------------------- */
const CASES = [
  {
    id: 1,
    title: "The Scarlet Key",
    mode: "decrypt",
    story: `
Suatu malam Sherlock menemukan pesan rahasia di ruang tamu Baker Street. 
Pesan itu ditulis dengan tinta merah. Ia teringat pada kasus lama di mana 
Irene Adler pernah memberinya setangkai bunga merah yang indah. 
Sherlock tersenyum, seolah mengingat sesuatu yang penting.
    `,
    key: "ROSE",
    ciphertext: "LAFYEUPRRP",
    plaintext: "MEETATNOON",
    hint: "Ia bukan sekadar bunga, tapi tanda cinta yang merah.",
    difficulty: "Easy",
  },
  {
    id: 2,
    title: "The Hound's Secret",
    mode: "decrypt",
    story: `
Dr. Watson menerima telegram dari Dartmoor tentang kasus aneh mengenai 
seekor anjing besar yang menakutkan. Dalam investigasi, mereka menemukan 
catatan kuno dengan tulisan misterius. Sherlock menyadari bahwa petunjuk 
terletak pada hewan yang menjadi pusat misteri di rawa tersebut.
    `,
    key: "HOUND",
    ciphertext: "CBRLCSWGKYSL",
    plaintext: "BASKERVILLE",
    hint: "Bukan kucing, bukan serigala. Teman setia manusia yang besar.",
    difficulty: "Easy",
  },
  {
    id: 3,
    title: "The Crown Conspiracy",
    mode: "encrypt",
    story: `
Moriarty merencanakan pencurian mahkota kerajaan. Ia harus mengirim pesan 
rahasia kepada kroninya. Pesan harus dienkripsi dengan kata yang melambangkan 
objek kekuasaan tertinggi yang menjadi target mereka—simbol kerajaan 
yang bertahta di kepala raja.
    `,
    key: "CROWN",
    plaintext: "STEALTHECROWN",
    ciphertext: "TMFBTZKBROWNOZ",
    hint: "Apa yang dikenakan raja di kepala saat upacara?",
    difficulty: "Medium",
  },
  {
    id: 4,
    title: "The Baker Street Address",
    mode: "decrypt",
    story: `
Seorang klien mengirim surat dengan alamat terenkripsi. Sherlock tahu bahwa 
kunci pesan ini adalah nomor rumahnya yang legendaris di jalan tempat 
ia tinggal. Kombinasi angka yang selalu ia sebut sebagai rumah kedua.
    `,
    key: "TWOTWOONEBBAKER",
    ciphertext: "PTTHNEQVLENCZY",
    plaintext: "LONDONMYSTERY",
    hint: "Nomor rumah Sherlock: 221B. Gabungkan dengan nama jalannya.",
    difficulty: "Medium",
  },
  {
    id: 5,
    title: "The Violin Message",
    mode: "decrypt",
    story: `
Sherlock sedang memainkan alat musiknya yang paling ia cintai di malam hari.
Watson menemukan partitur musik dengan not-not yang aneh. Di balik partitur,
tertulis pesan terenkripsi. Sherlock berbisik: "Musik adalah kuncinya, Watson.
Alat musik yang menemani setiap pemikiranku."
    `,
    key: "VIOLIN",
    ciphertext: "FZQLEHLYZMSX",
    plaintext: "MUSICMYSTERY",
    hint: "Alat musik gesek dengan 4 senar, favorit Sherlock Holmes.",
    difficulty: "Easy",
  },
  {
    id: 6,
    title: "The Moriarty Challenge",
    mode: "encrypt",
    story: `
Profesor Moriarty menantang Sherlock dengan teka-teki. "Aku adalah musuh 
terbesarmu, Holmes. Nama keluargaku adalah kunci untuk memahami pesanku."
Pesan yang harus dienkripsi: "DEFEATHOLMES"
    `,
    key: "MORIARTY",
    plaintext: "DEFEATHOLMES",
    ciphertext: "TKGFMDFIUTKL",
    hint: "Siapa musuh bebuyutan Sherlock Holmes?",
    difficulty: "Easy",
  },
  {
    id: 7,
    title: "The Thames Riddle",
    mode: "decrypt",
    story: `
Sebuah mayat ditemukan mengapung di sungai besar yang membelah London.
Di saku korban, detektif menemukan kertas basah dengan tulisan samar.
Sherlock menyimpulkan: "Air adalah saksi bisu. Nama sungai ini 
adalah kunci dari pesan sang pembunuh."
    `,
    key: "THAMES",
    ciphertext: "ERYLMUDMGSMUZY",
    plaintext: "MURDERMYSTERY",
    hint: "Sungai terpanjang di Inggris yang mengalir melewati London.",
    difficulty: "Medium",
  },
  {
    id: 8,
    title: "The Opium Den Secret",
    mode: "decrypt",
    story: `
Sherlock menyamar memasuki tempat gelap di East End London. Tempat ini 
dipenuhi asap dan bau khas. Di sana, ia menemukan catatan dalam bahasa 
sandi. Kunci pesan ini adalah nama zat yang dikonsumsi orang-orang di 
tempat haram tersebut.
    `,
    key: "OPIUM",
    ciphertext: "BECUERUPRV",
    plaintext: "ADDICTION",
    hint: "Narkotika yang umum di era Victoria, berasal dari bunga poppy.",
    difficulty: "Hard",
  },
  {
    id: 9,
    title: "The Irene Adler Enigma",
    mode: "encrypt",
    story: `
Irene Adler, "The Woman" dalam hidup Sherlock, mengirim pesan cinta 
yang harus dienkripsi. Ia memilih nama panggilannya sendiri sebagai kunci.
Pesan yang harus dikirim: "TOTHEDETECTIVE"
    `,
    key: "IRENE",
    plaintext: "TOTHEDETECTIVE",
    ciphertext: "UMPMDLNSRDPNXI",
    hint: "Wanita satu-satunya yang pernah mengalahkan Sherlock Holmes.",
    difficulty: "Medium",
  },
  {
    id: 10,
    title: "The Final Problem",
    mode: "decrypt",
    story: `
Di tepi air terjun Reichenbach, Sherlock menemukan pesan terakhir Moriarty.
Lokasi inilah yang menjadi saksi pertarungan terakhir mereka. Nama tempat
bersejarah ini menyimpan rahasia pesan terenkripsi sang profesor.
    `,
    key: "REICHENBACH",
    ciphertext: "AHBDOARLCU",
    plaintext: "FINALFIGHT",
    hint: "Air terjun di Swiss tempat pertarungan terakhir Holmes vs Moriarty.",
    difficulty: "Hard",
  },
];

/* ------------------------------ Playfair core ------------------------------ */
function createMatrix(key) {
  key = key.toUpperCase().replace(/J/g, "I");
  const alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"; // without J
  const used = [];
  for (const ch of key) {
    if (/^[A-Z]$/.test(ch) && !used.includes(ch)) used.push(ch);
  }
  for (const ch of alphabet) if (!used.includes(ch)) used.push(ch);
  const matrix = [];
  for (let i = 0; i < 5; i++) matrix.push(used.slice(i * 5, i * 5 + 5));
  return matrix;
}

function findPos(matrix, ch) {
  for (let r = 0; r < 5; r++) {
    for (let c = 0; c < 5; c++) {
      if (matrix[r][c] === ch) return [r, c];
    }
  }
  return [-1, -1];
}

function prepareText(s) {
  s = s.toUpperCase().replace(/J/g, "I").replace(/[^A-Z]/g, "");
  let out = "";
  for (let i = 0; i < s.length; ) {
    const a = s[i];
    if (i + 1 < s.length) {
      const b = s[i + 1];
      if (a === b) {
        out += a + "X";
        i += 1;
      } else {
        out += a + b;
        i += 2;
      }
    } else {
      out += a + "X";
      i += 1;
    }
  }
  return out;
}

function encrypt(plaintext, key) {
  const matrix = createMatrix(key);
  const text = prepareText(plaintext);
  let res = "";
  for (let i = 0; i < text.length; i += 2) {
    const a = text[i], b = text[i + 1];
    const [r1, c1] = findPos(matrix, a);
    const [r2, c2] = findPos(matrix, b);
    if (r1 === r2) {
      res += matrix[r1][(c1 + 1) % 5];
      res += matrix[r2][(c2 + 1) % 5];
    } else if (c1 === c2) {
      res += matrix[(r1 + 1) % 5][c1];
      res += matrix[(r2 + 1) % 5][c2];
    } else {
      res += matrix[r1][c2];
      res += matrix[r2][c1];
    }
  }
  return res;
}

function decrypt(ciphertext, key) {
  const matrix = createMatrix(key);
  let res = "";
  for (let i = 0; i < ciphertext.length; i += 2) {
    const a = ciphertext[i], b = ciphertext[i + 1];
    const [r1, c1] = findPos(matrix, a);
    const [r2, c2] = findPos(matrix, b);
    if (r1 === r2) {
      res += matrix[r1][(c1 + 4) % 5];
      res += matrix[r2][(c2 + 4) % 5];
    } else if (c1 === c2) {
      res += matrix[(r1 + 4) % 5][c1];
      res += matrix[(r2 + 4) % 5][c2];
    } else {
      res += matrix[r1][c2];
      res += matrix[r2][c1];
    }
  }
  return cleanDecryptedText(res);
}

function cleanDecryptedText(text) {
  // Remove filler X between duplicate letters and a trailing padding X
  const out = [];
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    const prev = out.length ? out[out.length - 1] : null;
    const next = i + 1 < text.length ? text[i + 1] : null;
    if (ch === "X" && prev && prev === next) continue;
    out.push(ch);
  }
  if (out.length && out[out.length - 1] === "X") out.pop();
  return out.join("");
}

/* ------------------------------- UI helpers ------------------------------- */
const el = (sel, parent = document) => parent.querySelector(sel);
const els = (sel, parent = document) => [...parent.querySelectorAll(sel)];
const escape = (s) => (s || "").replace(/[&<>"]+/g, (m) => ({"&":"&amp;","<":"&lt;",
  ">":"&gt;","\"":"&quot;"}[m]));

function badgeForDifficulty(diff) {
  const d = diff.toLowerCase();
  if (d === "easy") return "badge easy";
  if (d === "medium") return "badge medium";
  return "badge hard";
}

function renderMatrix(container, key) {
  const matrix = createMatrix(key);
  container.innerHTML = "";
  const wrap = document.createElement("div");
  wrap.className = "matrix";
  for (let r = 0; r < 5; r++) {
    for (let c = 0; c < 5; c++) {
      const cell = document.createElement("div");
      cell.className = "cell";
      cell.textContent = matrix[r][c];
      wrap.appendChild(cell);
    }
  }
  container.appendChild(wrap);
}

/* ------------------------------ App rendering ----------------------------- */
let state = {
  player: "Detective",
  score: 0,
  selectedCaseId: null,
  attempts: 0,
  maxAttempts: 3,
  filter: "all",
};

function formatMode(mode) {
  return mode === "decrypt" ? "🕵️ Sherlock (Decrypt)" : "🎩 Moriarty (Encrypt)";
}

function header() {
  return `
    <div class="header">
      <div class="brand">
        <div class="logo"><span>🕵️‍♂️</span></div>
        <div class="title">Sherlock Cipher Challenge</div>
      </div>
      <div class="score">
        <span class="badge">⭐ Score: <strong id="score">${state.score}</strong></span>
        <span class="badge">🧠 Attempts: <strong id="attempts">${state.attempts}/${state.maxAttempts}</strong></span>
      </div>
    </div>
  `;
}

function hero() {
  return `
    <div class="panel hero">
      <h1>Welcome to 221B Baker Street</h1>
      <p>Crack Playfair ciphers with style. Find the hidden key in each case file, then decrypt or encrypt the message.</p>
      <div class="controls">
        <input id="playerName" class="input" placeholder="Enter your detective name" value="${escape(
          state.player
        )}" />
        <select id="filter" class="select">
          <option value="all" ${state.filter === "all" ? "selected" : ""}>All difficulties</option>
          <option value="Easy" ${state.filter === "Easy" ? "selected" : ""}>Easy</option>
          <option value="Medium" ${state.filter === "Medium" ? "selected" : ""}>Medium</option>
          <option value="Hard" ${state.filter === "Hard" ? "selected" : ""}>Hard</option>
        </select>
        <button id="resetScore" class="button">Reset Score</button>
      </div>
    </div>
  `;
}

function caseList() {
  const list = CASES.filter((c) =>
    state.filter === "all" ? true : c.difficulty === state.filter
  );
  return `
    <div class="card case-list">
      <h3>Case Files</h3>
      <table class="table">
        <thead><tr><th>ID</th><th>Title</th><th>Mode</th><th>Difficulty</th><th></th></tr></thead>
        <tbody>
        ${list
          .map(
            (c) => `
            <tr>
              <td>${c.id}</td>
              <td>${escape(c.title)}</td>
              <td><span class="badge mode">${formatMode(c.mode)}</span></td>
              <td><span class="${badgeForDifficulty(c.difficulty)}">${c.difficulty}</span></td>
              <td><button class="button primary select-case" data-id="${c.id}">Open</button></td>
            </tr>`
          )
          .join("")}
        </tbody>
      </table>
    </div>
  `;
}

function caseDetails() {
  const c = CASES.find((x) => x.id === state.selectedCaseId) || CASES[0];
  if (!state.selectedCaseId) state.selectedCaseId = c.id;
  return `
    <div class="card case-details">
      <div style="display:flex; align-items:center; gap:8px; justify-content:space-between;">
        <h3>Case #${c.id}: ${escape(c.title)}</h3>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <span class="badge mode">${formatMode(c.mode)}</span>
          <span class="${badgeForDifficulty(c.difficulty)}">${c.difficulty}</span>
        </div>
      </div>
      <div class="story" style="margin-top:8px;">${escape(c.story)}</div>
      <div style="display:flex; gap:16px; margin-top:14px; flex-wrap:wrap; align-items:center;">
        <button id="showHint" class="button">Hint</button>
        <button id="showSolution" class="button danger">Reveal Solution</button>
      </div>
      <div id="hintBox" style="display:none; margin-top:10px;" class="hint"></div>
      <div class="panel" style="margin-top:16px; padding:14px;">
        <div style="display:flex; gap:14px; align-items:center; flex-wrap:wrap;">
          <input id="keyInput" class="input" placeholder="Enter discovered key" />
          <button id="verifyKey" class="button accent">Unlock Matrix</button>
        </div>
        <div id="matrixBox" style="margin-top:14px;"></div>
      </div>
      <div class="panel" style="margin-top:16px; padding:14px;">
        ${c.mode === "decrypt"
          ? `
          <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
            <div class="badge">Ciphertext</div>
            <code class="kbd">${c.ciphertext}</code>
          </div>
          <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin-top:12px;">
            <input id="answerPlain" class="input" placeholder="Type your decrypted plaintext" style="min-width:280px;" />
            <button id="submitPlain" class="button success">Submit</button>
          </div>
        `
          : `
          <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
            <div class="badge">Plaintext</div>
            <code class="kbd">${c.plaintext}</code>
          </div>
          <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin-top:12px;">
            <input id="answerCipher" class="input" placeholder="Type your encrypted ciphertext" style="min-width:280px;" />
            <button id="submitCipher" class="button success">Submit</button>
          </div>
        `}
        <div id="feedback" style="margin-top:10px;"></div>
      </div>
    </div>
  `;
}

function layout() {
  return `
    ${header()}
    <div class="container">
      ${hero()}
      <div class="grid">
        ${caseList()}
        ${caseDetails()}
      </div>
    </div>
    <div class="footer">Crafted with deduction and <span style="color:var(--accent)">Playfair</span>. View <a class="link" href="#" id="showHow">how it works</a>.</div>
  `;
}

function render() {
  el("#app").innerHTML = layout();
  bindEvents();
}

/* --------------------------------- Events -------------------------------- */
function bindEvents() {
  el("#playerName").addEventListener("input", (e) => {
    state.player = e.target.value || "Detective";
  });
  el("#filter").addEventListener("change", (e) => {
    state.filter = e.target.value;
    render();
  });
  el("#resetScore").addEventListener("click", () => {
    state.score = 0; state.attempts = 0; render();
  });
  els(".select-case").forEach((btn) =>
    btn.addEventListener("click", () => {
      state.selectedCaseId = Number(btn.getAttribute("data-id"));
      state.attempts = 0;
      render();
    })
  );

  const c = CASES.find((x) => x.id === state.selectedCaseId) || CASES[0];
  const matrixBox = el("#matrixBox");
  const keyInput = el("#keyInput");
  const hintBox = el("#hintBox");

  el("#showHint").addEventListener("click", () => {
    hintBox.textContent = c.hint;
    hintBox.style.display = "block";
  });
  el("#showSolution").addEventListener("click", () => {
    // Show solution: key + matrix + correct text
    const details = document.createElement("div");
    details.innerHTML = `
      <div style="margin:10px 0;">
        <div class="badge">Correct Key</div>
        <code class="kbd">${c.key}</code>
      </div>
      <div style="margin:10px 0;">
        <div class="badge">Matrix</div>
        <div id="solutionMatrix"></div>
      </div>
      <div style="margin:10px 0;">
        ${c.mode === "decrypt" ? `<div class="badge">Plaintext</div> <code class="kbd">${c.plaintext}</code>` : `<div class="badge">Ciphertext</div> <code class="kbd">${c.ciphertext}</code>`}
      </div>
    `;
    const fb = el("#feedback");
    fb.innerHTML = "";
    fb.appendChild(details);
    renderMatrix(el("#solutionMatrix", details), c.key);
  });

  el("#verifyKey").addEventListener("click", () => {
    const guess = (keyInput.value || "").trim().toUpperCase();
    if (!guess) return;
    if (guess === c.key.toUpperCase()) {
      el("#feedback").innerHTML = `<div class="badge" style="background:#12251a;border-color:#1f6f3a;">✅ Brilliant! Matrix unlocked.</div>`;
      renderMatrix(matrixBox, guess);
    } else {
      state.attempts++;
      el("#attempts").textContent = `${state.attempts}/${state.maxAttempts}`;
      const remaining = state.maxAttempts - state.attempts;
      el("#feedback").innerHTML = `<div class="badge" style="background:#261313;border-color:#7f3030;">❌ Wrong key. Attempts left: ${Math.max(
        remaining,
        0
      )}</div>`;
      if (remaining <= 0) {
        // auto show solution section
        el("#showSolution").click();
      }
    }
  });

  if (c.mode === "decrypt") {
    el("#submitPlain").addEventListener("click", () => {
      const ans = (el("#answerPlain").value || "").toUpperCase().replace(/[^A-Z]/g, "").replace(/J/g, "I");
      const correct = c.plaintext.toUpperCase().replace(/J/g, "I");
      if (ans === correct || ans.replace(/X/g, "") === correct.replace(/X/g, "")) {
        state.score += 100;
        el("#score").textContent = String(state.score);
        el("#feedback").innerHTML = `<div class="badge" style="background:#12251a;border-color:#1f6f3a;">🎉 Case solved! +100</div>`;
      } else {
        const actual = decrypt(c.ciphertext, c.key);
        state.score += 30;
        el("#score").textContent = String(state.score);
        el("#feedback").innerHTML = `<div class="badge" style="background:#261313;border-color:#7f3030;">❌ Not quite. Correct plaintext: <code class="kbd">${actual}</code> (+30)</div>`;
      }
    });
  } else {
    el("#submitCipher").addEventListener("click", () => {
      const ans = (el("#answerCipher").value || "").toUpperCase().replace(/[^A-Z]/g, "");
      const correct = c.ciphertext.toUpperCase();
      if (ans === correct) {
        state.score += 100;
        el("#score").textContent = String(state.score);
        el("#feedback").innerHTML = `<div class="badge" style="background:#12251a;border-color:#1f6f3a;">🎉 Perfect encryption! +100</div>`;
      } else {
        const actual = encrypt(c.plaintext, c.key);
        state.score += 30;
        el("#score").textContent = String(state.score);
        el("#feedback").innerHTML = `<div class="badge" style="background:#261313;border-color:#7f3030;">❌ Not quite. Correct ciphertext: <code class="kbd">${actual}</code> (+30)</div>`;
      }
    });
  }

  el("#showHow").addEventListener("click", (e) => {
    e.preventDefault();
    const text = `Playfair Cipher Rules:\n\n- Build a 5x5 matrix from the key (J merges with I).\n- Prepare text in digraphs; duplicate letters are split with X; odd length padded with X.\n- Encrypt:\n  • Same row: shift right.\n  • Same column: shift down.\n  • Rectangle: swap columns.\n- Decrypt is the inverse (left/up).`;
    alert(text);
  });
}

render();

/* --------------------- Optional: React + TSX instructions ------------------
If you prefer a TSX React UI, you can scaffold a Vite React + TS template and
port the render functions to components. Because this project has no bundler,
we kept it dependency-free. Ask me to convert to React/TSX and I'll set it up
(with vite config and npm scripts) so you can `npm run dev` on Windows.
*/
