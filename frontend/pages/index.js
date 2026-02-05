export default function Home() {
  return (
    <div>
      <h1>📚 Library Dashboard</h1>
      <ul>
        <li>
          <a href="/members">Members</a>
        </li>
        <li>
          <a href="/books">Books</a>
        </li>
        <li>
          <a href="/borrow">Borrow / Return</a>
        </li>
        <li>
          <a href="/borrowed">Borrowed Books</a>
        </li>
      </ul>
    </div>
  );
}
