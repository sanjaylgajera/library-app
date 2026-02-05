import { useState } from "react";

export default function Borrowed() {
  const [id, setId] = useState("");
  const [books, setBooks] = useState([]);

  const load = async () => {
    const r = await fetch(`http://localhost:8000/members/${id}/borrowed-books`);
    setBooks(await r.json());
  };

  return (
    <div>
      <h2>Borrowed Books</h2>
      <input onChange={(e) => setId(e.target.value)} />
      <button onClick={load}>Load</button>
      <ul>
        {books.map((b) => (
          <li key={b.book_id}>
            {b.title} - {b.author}
          </li>
        ))}
      </ul>
    </div>
  );
}
