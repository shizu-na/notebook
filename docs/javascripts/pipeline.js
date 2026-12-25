// Each row uses one character per cycle, including idle slots.
for (const figure of document.querySelectorAll(".cycle-lab")) {
  const rows = figure.dataset.steps.split(",");
  const names = figure.dataset.names.split(",");
  const stages = { F: "IF", D: "ID", E: "EX", M: "MEM", W: "WB", 待: "待機" };
  const slider = figure.querySelector("input");
  const cursor = figure.querySelector(".cycle-cursor");
  const output = figure.querySelector("output");

  function showCycle() {
    const cycle = slider.valueAsNumber;
    const active = [];
    rows.forEach((steps, i) => {
      const stage = stages[steps[cycle - 1]];
      if (stage) active.push(names[i] + " は " + stage);
    });
    cursor.setAttribute("transform", "translate(" + (cycle - 1) * cursor.width.baseVal.value + " 0)");
    output.textContent = "第 " + cycle + " 周期　" + active.join("、");
  }

  slider.addEventListener("input", showCycle);
  figure.querySelector("button").addEventListener("click", () => {
    slider.value = slider.min;
    showCycle();
  });
  figure.querySelector(".desk-control").hidden = false;
  cursor.setAttribute("visibility", "visible");
  showCycle();
}
