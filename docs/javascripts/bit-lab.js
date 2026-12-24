// The four switches are an unsigned counter. Keep the diagram static for comparison.
(() => {
  const lab = document.querySelector(".bit-lab");
  if (!lab) return;
  const weights = [8, 4, 2, 1];
  let value = 5;
  const buttons = weights.map(weight => {
    const button = document.createElement("button");
    button.type = "button";
    button.addEventListener("click", () => {
      value ^= weight;
      render();
    });
    lab.querySelector(".bit-buttons").append(button);
    return button;
  });
  function render(carry = false) {
    buttons.forEach((button, i) => {
      const on = Boolean(value & weights[i]);
      button.setAttribute("aria-pressed", String(on));
      button.setAttribute("aria-label", weights[i] + " の桁");
      button.textContent = weights[i] + " の桁\n" + Number(on);
    });
    const terms = weights.filter(w => value & w);
    const sum = terms.length > 1 ? terms.join(" ＋ ") + " ＝ " : "";
    lab.querySelector("output").textContent = carry
      ? "15 ＋ 1 ＝ 16　→　下位 4 ビットは 0"
      : sum + value + "（10進数）";
  }
  lab.querySelector("[data-next]").addEventListener("click", () => {
    value = (value + 1) % 16;
    render(value === 0);
  });
  lab.querySelector("[data-reset]").addEventListener("click", () => {
    value = 5;
    render();
  });
  render();
  lab.hidden = false;
})();
