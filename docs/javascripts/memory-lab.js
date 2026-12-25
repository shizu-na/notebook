document.querySelectorAll(".memory-lab").forEach(figure => {
  const input = figure.querySelector("input");
  const output = figure.querySelector("output");
  const states = [
    "開始時（I, I）", "コア 0 が 0 を読む（E, I）",
    "コア 1 も 0 を読む（S, S）", "コア 0 が 1 を書く（M, I）",
    "コア 1 が最新の 1 を読む（S, S）"
  ];

  function update() {
    const value = input.valueAsNumber;
    switch (figure.dataset.demo) {
      case "offset": {
        const start = value / 4;
        figure.querySelectorAll(".memory-slot").forEach((slot, i) => {
          const used = i >= start && i < start + 16;
          slot.setAttribute("stroke", used ? "var(--note-pen)" : "var(--note-compare)");
          slot.setAttribute("stroke-dasharray", used ? "none" : "4 3");
        });
        output.value = `先頭 +${value} B　1 本目に ${16 - start} 個、2 本目に ${start} 個`;
        break;
      }
      case "mesi": {
        const focus = figure.querySelector(".mesi-focus");
        focus.setAttribute("visibility", "visible");
        focus.setAttribute("transform", `translate(0,${38 * value})`);
        output.value = states[value];
        break;
      }
      case "roof": {
        const point = figure.querySelector(".roof-point");
        const limit = Math.min(20, value);
        point.setAttribute("visibility", "visible");
        point.setAttribute("cx", 39 + 4.8 * value);
        point.setAttribute("cy", 171 - 6 * limit);
        const bound = value < 20 ? "帯域側" : value === 20 ? "両方が一致" : "演算側";
        output.value = `${value} FLOP/B　上限 ${limit} TFLOP/s（${bound}）`;
        break;
      }
    }
  }

  input.addEventListener("input", update);
  figure.querySelector("button").addEventListener("click", () => {
    input.value = input.defaultValue;
    update();
  });
  update();
  figure.querySelector(".desk-control").hidden = false;
});
