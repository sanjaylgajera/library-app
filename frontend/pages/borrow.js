import { useState } from "react";

export default function Borrow() {
  const [memberId, setMemberId] = useState("");
  const [bookId, setBookId] = useState("");

  const action = async (path) => {
    await fetch(`http://localhost:8000/${path}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ member_id: memberId, book_id: bookId }),
    });
    alert("Done");
  };

  return (
    <div>
      <h2>Borrow / Return</h2>
      <input
        placeholder="Member ID"
        onChange={(e) => setMemberId(e.target.value)}
      />
      <input
        placeholder="Book ID"
        onChange={(e) => setBookId(e.target.value)}
      />
      <button onClick={() => action("borrow")}>Borrow</button>
      <button onClick={() => action("return")}>Return</button>
    </div>
  );
}
