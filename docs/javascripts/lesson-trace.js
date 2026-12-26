// Each lesson retains a static trace for readers without JavaScript.
(() => {
  function lr() {
    const input = ["num", "+", "num", "$"];
    const cells = [
      ["s3", "", "", "1", "2"],
      ["", "s4", "acc", "", ""],
      ["", "r2", "r2", "", ""],
      ["", "r3", "r3", "", ""],
      ["s3", "", "", "", "5"],
      ["", "r1", "r1", "", ""],
    ];
    const keys = ["num", "+", "$", "E", "T"];
    const rules = {r1: ["E", 3], r2: ["E", 1], r3: ["T", 1]};
    const stack = [0], frames = [];
    let pos = 0;
    for (let step = 0; step < 8; step++) {
      const state = stack.at(-1), token = input[pos];
      const action = cells[state][keys.indexOf(token)];
      const rows = [
        ["スタック", stack.join(" ")],
        ["残り入力", input.slice(pos).join(" ")],
        ["ACTION[" + state + ", " + token + "]", action],
      ];
      let message = "受理。式が一つ残りました。";
      if (action.startsWith("s")) {
        message = token + " を積み、入力を一つ進めます。";
        stack.push(token, Number(action.slice(1)));
        pos++;
      } else if (rules[action]) {
        const [lhs, count] = rules[action];
        stack.splice(-2 * count);
        const base = stack.at(-1);
        const next = cells[base][keys.indexOf(lhs)];
        rows.push(["GOTO[" + base + ", " + lhs + "]", next]);
        stack.push(lhs, Number(next));
        message = count + " 組を外して " + lhs + " に還元。入力は進みません。";
      }
      if (rows.length === 3) rows.push(["GOTO", "使わない"]);
      frames.push({rows, message});
      if (action === "acc") break;
    }
    return frames;
  }

  function gc(barrier) {
    const write = barrier ? "C を調査待ちに加えます。" : "A は調査済みなので再訪しません。";
    const color = barrier ? "灰" : "白";
    const frames = [
      ["なし", "C", "灰", "白", "ルートは A と B。次は B を調べる予定です。"],
      ["C", "C", "灰", color, "A.ref = C　" + write],
      ["C", "なし", "灰", color, "B.ref = null　C へ行けるのは A からだけです。"],
      ["C", "なし", "黒", color, "B を調べ終えました。B からは C が見えません。"],
      ["C", "なし", "黒", barrier ? "黒" : "白", barrier
        ? "調査待ちの C も調べたので残ります。"
        : "灰が尽きました。A が使う C を誤って回収してしまいます。"],
    ];
    return frames.map(([a, b, bc, cc, message]) => ({
      rows: [["A（黒）", "参照先　" + a], ["B（" + bc + "）", "参照先　" + b], ["C の色", cc]],
      message,
    }));
  }

  function clock() {
    const bits = [1, 1, 0, 1], dirty = [0, 1, 0, 0];
    const frames = [];
    for (let hand = 0; hand < bits.length; hand++) {
      const page = "P" + (hand + 1);
      const rows = bits.map((bit, i) => [
        (i === hand ? "針 → " : "") + "P" + (i + 1), "A=" + bit + "　D=" + dirty[i],
      ]);
      if (!bits[hand]) {
        frames.push({rows: rows.map(row => row.slice()), message: page + " を選択。未変更なので書き戻しは不要です。"});
        rows[hand] = ["新ページ", "A=1　D=0"];
        rows[hand + 1][0] = "針 → P4";
        frames.push({rows: rows.map(row => row.slice()), message: "新ページを読み、次の針は P4 です。"});
        break;
      }
      frames.push({rows, message: page + " は参照済み。次に A だけを 0 にして針を進めます。"});
      bits[hand] = 0;
    }
    return frames;
  }

  function race(serial) {
    const local = ["未読", "未読"];
    let count = 0;
    const frames = [];
    function record(message) {
      frames.push({rows: [["共有値", count], ["A の書く値", local[0]], ["B の書く値", local[1]]], message});
    }
    record("二人が各 1 件を加算します。最後に残る値を予想します。");
    for (const i of (serial ? [0, 0, 1, 1] : [0, 1, 0, 1])) {
      const name = i ? "B" : "A";
      if (local[i] === "未読") {
        local[i] = count + 1;
        record(name + " が " + count + " を読み、手元で 1 を足します。");
      } else {
        count = local[i];
        record(name + " が " + count + " を書きます。" +
          (i ? (serial ? "両方の予約が残りました。" : "A と同じ値を上書きしました。") : ""));
      }
    }
    return frames;
  }

  function mount(root) {
    if (root.childElementCount) return;
    const type = root.dataset.trace;
    const build = {lr, gc, clock, race}[type];
    let step = 0, barrier = false;
    const controls = document.createElement("div");
    controls.className = "desk-control";
    function button(label, handler) {
      const el = document.createElement("button");
      el.type = "button";
      el.textContent = label;
      el.addEventListener("click", handler);
      controls.append(el);
      return el;
    }
    const display = document.createElement("div");
    display.setAttribute("role", "status");
    display.setAttribute("aria-atomic", "true");
    const previous = button("戻る", () => { step--; show(); });
    const next = button("次へ", () => { step++; show(); });
    button("最初から", () => { step = 0; barrier = false; show(); });
    const toggle = (type === "gc" || type === "race") && button("", () => { barrier = !barrier; show(); });
    function show() {
      const frames = build(barrier);
      const {rows, message} = frames[step];
      previous.disabled = step === 0;
      next.disabled = step === frames.length - 1;
      if (toggle) {
        toggle.textContent = (type === "race" ? "直列実行　" : "挿入時のバリア　") + (barrier ? "あり" : "なし");
        toggle.setAttribute("aria-pressed", String(barrier));
      }
      display.replaceChildren();
      const title = document.createElement("strong");
      title.textContent = "手順 " + (step + 1) + " / " + frames.length;
      display.append(title);
      for (const [key, value] of rows) {
        const row = document.createElement("div");
        if (/^(ACTION|GOTO\[|針|共有値|C の色)/.test(key)) row.className = "trace-focus";
        const label = document.createElement("span");
        label.textContent = key;
        const data = document.createElement("b");
        data.textContent = value;
        row.append(label, data);
        display.append(row);
      }
      const note = document.createElement("p");
      note.textContent = message;
      display.append(note);
    }
    root.append(display, controls);
    show();
    root.hidden = false;
  }

  const setup = () => document.querySelectorAll("[data-trace]").forEach(mount);
  setup();
  if (typeof document$ !== "undefined") document$.subscribe(setup);
})();
