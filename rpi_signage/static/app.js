const table = document.getElementById("videoTable");
const dropArea = document.getElementById("drop-area");
const fileInput = document.getElementById("fileInput");

// Fetch video list
async function loadVideos() {
  const res = await fetch("/api/videos");
  const files = await res.json();
  table.innerHTML = "";
  files.forEach(f => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${f}</td>
      <td>
        <button class="btn btn-danger btn-sm" onclick="deleteVideo('${f}')">Delete</button>
      </td>`;
    table.appendChild(row);
  });
}

// Delete video
async function deleteVideo(filename) {
  await fetch("/api/videos/" + filename, { method: "DELETE" });
  loadVideos();
}

// Upload file
function uploadFile(file) {
  const formData = new FormData();
  formData.append("file", file);
  fetch("/api/upload", { method: "POST", body: formData })
    .then(() => loadVideos());
}

// Drag & drop
dropArea.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", e => uploadFile(e.target.files[0]));

dropArea.addEventListener("dragover", e => {
  e.preventDefault();
  dropArea.classList.add("dragover");
});

dropArea.addEventListener("dragleave", () => dropArea.classList.remove("dragover"));
dropArea.addEventListener("drop", e => {
  e.preventDefault();
  dropArea.classList.remove("dragover");
  if (e.dataTransfer.files.length > 0) {
    uploadFile(e.dataTransfer.files[0]);
  }
});

// Reload button
document.getElementById("reloadBtn").addEventListener("click", async () => {
  await fetch("/api/reload", { method: "POST" });
});

loadVideos();