/* 初回訪問時の確認モーダル（個人の学習ノートである旨のワンクッション） */
(function () {
  var ACK_KEY = "notebook_personal_notice_ack_v1";
  var root = document.documentElement;

  function isAcknowledged() {
    try {
      return localStorage.getItem(ACK_KEY) === "1";
    } catch (_) {
      return false;
    }
  }

  function saveAcknowledged() {
    try {
      localStorage.setItem(ACK_KEY, "1");
    } catch (_) {
      /* プライベートブラウジング等で保存不可でもこのページの閲覧は許可する */
    }
  }

  if (isAcknowledged()) return;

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
      '<h2 id="personal-notice-title" class="notice-gate-title">閲覧前のご案内</h2>' +
      '<p class="notice-gate-text">このサイトは、個人の学習・備忘のために整理したノートです。公的な解説サイトや教科書ではありません。</p>' +
      '<ul class="notice-gate-list">' +
      "<li>内容の正確性・最新性・網羅性は保証しておらず、誤りや独自解釈を含む場合があります。</li>" +
      "<li>出典としての参照・引用、および実務・学習上の判断根拠としての利用はご遠慮ください。</li>" +
      "</ul>" +
      '<div class="notice-gate-actions">' +
      '<button type="button" class="notice-gate-btn" id="personal-notice-accept">理解して閲覧する</button>' +
      "</div>" +
      '<p class="notice-gate-footnote">この案内は現在のブラウザでは初回のみ表示されます。</p>' +
      "</div>";

    document.body.appendChild(overlay);

    var acceptBtn = document.getElementById("personal-notice-accept");
    if (acceptBtn) {
      acceptBtn.focus();
      acceptBtn.addEventListener("click", function () {
        saveAcknowledged();
        root.classList.remove("has-notice-gate");
        overlay.remove();
      });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", showGate);
  } else {
    showGate();
  }
})();
