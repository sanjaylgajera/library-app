import { useState } from "react";

export default function Members() {
  const [name, setName] = useState("");

  const submit = async () => {
    await fetch("http://localhost:8000/members", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name }),
    });
    alert("Member created");
  };

  return (
    <div>
      <h2>Create Member</h2>
      <input onChange={(e) => setName(e.target.value)} />
      <button onClick={submit}>Create</button>
    </div>
  );
}
