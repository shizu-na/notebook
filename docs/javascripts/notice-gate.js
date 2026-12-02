/* 初回訪問時の合言葉ゲート（個人の学習ノートである旨のワンクッション） */
(function () {
  var GATE_KEY = "notebook_passphrase_gate_v1";
  var EXPECTED_HASH =
    "a8b710e4f4483ea1e9ff376ea68f9adaf222f49636a4642ed0930f17c6ecc46c";
  var root = document.documentElement;

  function isUnlocked() {
    try {
      return localStorage.getItem(GATE_KEY) === "1";
    } catch (_) {
      return false;
    }
  }

  function saveUnlocked() {
    try {
      localStorage.setItem(GATE_KEY, "1");
    } catch (_) {
      /* プライベートブラウジング等で保存不可でもこのページの閲覧は許可する */
    }
  }

  // 純JSによるSHA-256（file:// 等の非セキュアコンテキスト向けフォールバック）
  function sha256Fallback(str) {
    var bytes = new TextEncoder().encode(str);
    var k = [
      0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1,
      0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
      0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786,
      0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
      0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147,
      0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
      0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b,
      0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
      0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a,
      0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
      0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
    ];
    var h = [
      0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
      0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
    ];
    var bitLen = bytes.length * 8;
    var paddedLen = Math.ceil((bytes.length + 9) / 64) * 64;
    var msg = new Uint8Array(paddedLen);
    msg.set(bytes);
    msg[bytes.length] = 0x80;
    var view = new DataView(msg.buffer);
    view.setUint32(paddedLen - 8, Math.floor(bitLen / 0x100000000), false);
    view.setUint32(paddedLen - 4, bitLen >>> 0, false);

    var w = new Uint32Array(64);
    for (var offset = 0; offset < paddedLen; offset += 64) {
      for (var i = 0; i < 16; i++) {
        w[i] = view.getUint32(offset + i * 4, false);
      }
      for (var j = 16; j < 64; j++) {
        var s0 =
          ((w[j - 15] >>> 7) | (w[j - 15] << 25)) ^
          ((w[j - 15] >>> 18) | (w[j - 15] << 14)) ^
          (w[j - 15] >>> 3);
        var s1 =
          ((w[j - 2] >>> 17) | (w[j - 2] << 15)) ^
          ((w[j - 2] >>> 19) | (w[j - 2] << 13)) ^
          (w[j - 2] >>> 10);
        w[j] = (w[j - 16] + s0 + w[j - 7] + s1) >>> 0;
      }
      var a = h[0], b = h[1], c = h[2], d = h[3];
      var e = h[4], f = h[5], g = h[6], hh = h[7];
      for (var r = 0; r < 64; r++) {
        var S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
        var ch = (e & f) ^ (~e & g);
        var temp1 = (hh + S1 + ch + k[r] + w[r]) >>> 0;
        var S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
        var maj = (a & b) ^ (a & c) ^ (b & c);
        var temp2 = (S0 + maj) >>> 0;
        hh = g; g = f; f = e; e = (d + temp1) >>> 0;
        d = c; c = b; b = a; a = (temp1 + temp2) >>> 0;
      }
      h[0] = (h[0] + a) >>> 0;
      h[1] = (h[1] + b) >>> 0;
      h[2] = (h[2] + c) >>> 0;
      h[3] = (h[3] + d) >>> 0;
      h[4] = (h[4] + e) >>> 0;
      h[5] = (h[5] + f) >>> 0;
      h[6] = (h[6] + g) >>> 0;
      h[7] = (h[7] + hh) >>> 0;
    }
    return h
      .map(function (v) {
        return ("00000000" + v.toString(16)).slice(-8);
      })
      .join("");
  }

  function sha256Hex(str) {
    if (window.crypto && window.crypto.subtle && window.TextEncoder) {
      var data = new TextEncoder().encode(str);
      return window.crypto.subtle.digest("SHA-256", data).then(function (buf) {
        return Array.prototype.map
          .call(new Uint8Array(buf), function (b) {
            return ("00" + b.toString(16)).slice(-2);
          })
          .join("");
      });
    }
    return Promise.resolve(sha256Fallback(str));
  }

  if (isUnlocked()) {
    root.classList.remove("has-notice-gate");
    return;
  }

  function showGate() {
    if (document.getElementById("personal-notice-gate")) return;

    root.classList.add("has-notice-gate");

    var overlay = document.createElement("div");
    overlay.id = "personal-notice-gate";
    overlay.className = "notice-gate-overlay";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-labelledby", "personal-notice-title");

    overlay.innerHTML =
      '<div class="notice-gate-dialog">' +
      '<p class="notice-gate-badge">Personal Study Notes</p>' +
      '<h2 id="personal-notice-title" class="notice-gate-title">閲覧前の確認</h2>' +
      '<p class="notice-gate-text">このサイトは個人の学習・備忘のために整理したノートです。正確性・最新性は保証しておらず、出典としての参照・引用は想定していません。</p>' +
      '<form class="notice-gate-form" id="personal-notice-form" autocomplete="off">' +
      '<label class="notice-gate-label" for="personal-notice-input">閲覧するには合言葉を入力してください</label>' +
      '<div class="notice-gate-input-row">' +
      '<input type="text" id="personal-notice-input" class="notice-gate-input" placeholder="合言葉を入力" autocomplete="off" autocapitalize="off" spellcheck="false" required>' +
      '<button type="submit" class="notice-gate-btn">閲覧する</button>' +
      "</div>" +
      '<p class="notice-gate-error" id="personal-notice-error" role="alert" aria-live="polite"></p>' +
      "</form>" +
      '<p class="notice-gate-footnote">一度認証すると、このブラウザでは次回以降スキップされます。</p>' +
      "</div>";

    document.body.appendChild(overlay);

    var form = document.getElementById("personal-notice-form");
    var input = document.getElementById("personal-notice-input");
    var errorEl = document.getElementById("personal-notice-error");

    if (input) {
      input.focus();
    }

    if (form && input && errorEl) {
      form.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var value = input.value.trim();
        if (!value) {
          errorEl.textContent = "合言葉を入力してください。";
          input.focus();
          return;
        }
        sha256Hex(value).then(function (hash) {
          if (hash === EXPECTED_HASH) {
            saveUnlocked();
            root.classList.remove("has-notice-gate");
            overlay.remove();
          } else {
            errorEl.textContent = "合言葉が正しくありません。";
            input.select();
            input.focus();
          }
        });
      });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", showGate);
  } else {
    showGate();
  }
})();
