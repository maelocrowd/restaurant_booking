import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000/api";

async function getRestaurants() {
  const res = await fetch(`${API_BASE}/restaurants/`, { next: { revalidate: 30 } });
  if (!res.ok) {
    throw new Error("Failed to fetch restaurants");
  }
  return res.json();
}

export default async function HomePage() {
  const restaurants = await getRestaurants().catch(() => []);

  return (
    <div className="space-y-6">
      <section className="card">
        <h2 className="mb-2 text-2xl font-semibold">Book your table</h2>
        <p className="mb-4 text-sm text-slate-600">
          Choose a restaurant, pick a date and time, and reserve your table in a few clicks.
        </p>
      </section>

      <section className="space-y-3">
        <h3 className="text-lg font-semibold">Restaurants</h3>
        {restaurants.length === 0 ? (
          <p className="text-sm text-slate-500">
            No restaurants found yet. Add one in the Django admin at <code>/admin</code>.
          </p>
        ) : (
          <div className="grid gap-4 md:grid-cols-2">
            {restaurants.map((r: any) => (
              <Link key={r.id} href={`/restaurants/${r.id}`} className="card block hover:shadow-lg">
                <h4 className="mb-1 text-lg font-semibold">{r.name}</h4>
                <p className="mb-2 text-sm text-slate-600 line-clamp-2">{r.description}</p>
                <p className="text-xs text-slate-500">
                  {r.address} · Capacity: {r.max_capacity}
                </p>
              </Link>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}



