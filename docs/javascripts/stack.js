for (const figure of document.querySelectorAll(".stack-lab")) {
  const steps = [
    [0, "main で呼び出す直前"],
    [1, "call foo で 0x40110C を保存"],
    [2, "foo が 8 B を確保"],
    [3, "call bar で 0x401184 を保存"],
    [2, "ret で foo の 0x401184 へ"],
    [1, "foo が 8 B を返す"],
    [0, "ret で main の 0x40110C へ"]
  ];
  const slider = figure.querySelector("input");
  const arrow = figure.querySelector(".stack-pointer");
  const output = figure.querySelector("output");

  function update() {
    const [depth, action] = steps[slider.valueAsNumber];
    const address = (0x8000 - depth * 8).toString(16).toUpperCase();
    arrow.setAttribute("transform", "translate(0," + depth * 49 + ")");
    arrow.setAttribute("visibility", "visible");
    for (const slot of figure.querySelectorAll("[data-slot]")) {
      slot.querySelector("rect").setAttribute("stroke-width", Number(slot.dataset.slot) === depth ? 3 : 1);
    }
    output.value = action + "　%rsp = 0x" + address;
    slider.setAttribute("aria-valuetext", output.value);
  }

  slider.addEventListener("input", update);
  figure.querySelector("button").addEventListener("click", () => {
    slider.value = slider.defaultValue;
    update();
  });
  figure.querySelector(".desk-control").hidden = false;
  update();
}
