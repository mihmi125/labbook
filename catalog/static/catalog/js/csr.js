const statusEl = document.querySelector("#status");
const errorEl = document.querySelector("#error");
const list = document.querySelector("#resources");

const loadResources = async () => {
  statusEl.textContent = "Laadin…";
  try {
    const response = await fetch("/api/demo/resources/");
    if (!response.ok) {
      throw new Error("HTTP " + response.status);
    }
    const items = await response.json();
    statusEl.textContent = items.length === 0 ? "Vahendeid pole." : "";
    items.forEach((item) => {
      const li = document.createElement("li");
      li.textContent = `${item.name} (${item.category}) - ${item.location}`;
      list.append(li);
    });
  } catch (error) {
    statusEl.textContent = "";
    errorEl.textContent = "Vahendite laadimine ebaõnnestus: " + error.message;
  }
};

loadResources();