const API = "/api";
// Demo account token (seeded by `manage.py seed`). Swap to another user's
// token to exercise multi-user behavior.
const TOKEN = "alice-demo-token";

async function api(path, options = {}) {
  const res = await fetch(API + path, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      Authorization: "Token " + TOKEN,
      ...(options.headers || {}),
    },
  });
  if (res.status === 204) return null;
  return res.json();
}

function render(todos) {
  const list = document.getElementById("todo-list");
  list.innerHTML = "";
  for (const todo of todos) {
    const li = document.createElement("li");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.className = "toggle";
    checkbox.dataset.id = String(todo.id);
    checkbox.checked = Boolean(todo.completed);

    const title = document.createElement("span");
    title.className = "title";
    title.textContent = todo.title;

    const deleteBtn = document.createElement("button");
    deleteBtn.className = "delete";
    deleteBtn.dataset.id = String(todo.id);
    deleteBtn.textContent = "delete";

    li.appendChild(checkbox);
    li.appendChild(title);
    li.appendChild(deleteBtn);
    list.appendChild(li);
  }
}

async function refresh() {
  const todos = await api("/todos/");
  render(todos);
}

document.getElementById("add-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const input = document.getElementById("new-title");
  const title = input.value.trim();
  if (!title) return;
  await api("/todos/", { method: "POST", body: JSON.stringify({ title }) });
  input.value = "";
  refresh();
});

document.getElementById("todo-list").addEventListener("click", async (e) => {
  const id = e.target.dataset.id;
  if (!id) return;
  if (e.target.classList.contains("delete")) {
    await api(`/todos/${id}/`, { method: "DELETE" });
    refresh();
  } else if (e.target.classList.contains("toggle")) {
    await api(`/todos/${id}/`, {
      method: "PATCH",
      body: JSON.stringify({ completed: e.target.checked }),
    });
  }
});

refresh();
