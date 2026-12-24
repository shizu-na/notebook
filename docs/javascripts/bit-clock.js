// 16 目盛りの時計。円弧の両端を少し空け、到着位置を点で示す。
(() => {
  const clock = document.querySelector(".desk-clock");
  if (!clock) return;
  const get = selector => clock.querySelector(selector);
  const input = get("input");
  function position(step) {
    const angle = step * Math.PI / 8;
    return [150 + 98 * Math.sin(angle), 150 - 98 * Math.cos(angle)];
  }
  function draw() {
    const n = Number(input.value);
    const end = (5 - n + 16) % 16;
    const [x, y] = position(end);
    get("[data-end]").setAttribute("cx", x);
    get("[data-end]").setAttribute("cy", y);
    const start = "M" + position(5).join(" ") + " A98 98 0 ";
    get('[data-route="forward"]').setAttribute("d", start + "1 1 " + position(end - .15).join(" "));
    get('[data-route="back"]').setAttribute("d", start + "0 0 " + position(end + .15).join(" "));
    get("[data-back]").textContent = "↶ " + n + " 戻る";
    get("[data-forward]").textContent = "↷ " + (16 - n) + " 進む";
    get("[data-sum]").textContent = "5 → " + end;
    get("output").textContent = n + " 歩";
    input.setAttribute("aria-valuetext", n + " 歩戻って " + end + " に到着");
    get("svg").setAttribute("aria-label", "5 から " + n + " 戻っても " + (16 - n) + " 進んでも " + end + " に着きます。");
  }
  input.addEventListener("input", draw);
  get("button").addEventListener("click", () => {
    input.value = "3";
    draw();
  });
  get(".desk-control").hidden = false;
  draw();
})();
