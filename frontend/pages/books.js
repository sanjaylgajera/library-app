import { useState } from "react";

export default function Books() {
  const [title, setTitle] = useState("");
  const [author, setAuthor] = useState("");

  const submit = async () => {
    await fetch("http://localhost:8000/books", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, author }),
    });
    alert("Book created");
  };

  return (
    <div>
      <h2>Create Book</h2>
      <input placeholder="Title" onChange={(e) => setTitle(e.target.value)} />
      <input placeholder="Author" onChange={(e) => setAuthor(e.target.value)} />
      <button onClick={submit}>Create</button>
    </div>
  );
}
