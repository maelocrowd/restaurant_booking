import { notFound } from "next/navigation";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000/api";

interface RestaurantPageProps {
  params: { id: string };
}

async function getRestaurant(id: string) {
  const res = await fetch(`${API_BASE}/restaurants/${id}/`, { cache: "no-store" });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error("Failed to fetch restaurant");
  return res.json();
}

async function createReservation(data: FormData, restaurantId: string) {
  "use server";

  const payload = {
    restaurant: Number(restaurantId),
    name: data.get("name"),
    email: data.get("email"),
    phone: data.get("phone"),
    date: data.get("date"),
    time: data.get("time"),
    party_size: Number(data.get("party_size")),
    notes: data.get("notes")
  };

  const res = await fetch(`${API_BASE}/reservations/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  });

  if (!res.ok) {
    console.error(await res.text());
    throw new Error("Failed to create reservation");
  }
}

export default async function RestaurantPage({ params }: RestaurantPageProps) {
  const restaurant = await getRestaurant(params.id);
  if (!restaurant) notFound();

  const handleSubmit = async (formData: FormData) => {
    "use server";
    await createReservation(formData, params.id);
  };

  return (
    <div className="grid gap-6 md:grid-cols-[2fr,3fr]">
      <section className="card space-y-3">
        <h2 className="text-2xl font-semibold">{restaurant.name}</h2>
        <p className="text-sm text-slate-600 whitespace-pre-line">{restaurant.description}</p>
        <p className="text-sm text-slate-500">
          {restaurant.address}
          <br />
          Phone: {restaurant.phone}
        </p>
        <p className="text-xs text-slate-500">
          Open: {restaurant.opening_time} – {restaurant.closing_time} · Capacity {restaurant.max_capacity}
        </p>
      </section>

      <section className="card space-y-4">
        <h3 className="text-lg font-semibold">Reserve a table</h3>
        <form action={handleSubmit} className="space-y-3">
          <div className="space-y-1">
            <label className="label" htmlFor="name">
              Name
            </label>
            <input id="name" name="name" className="input" required />
          </div>

          <div className="grid gap-3 md:grid-cols-2">
            <div className="space-y-1">
              <label className="label" htmlFor="email">
                Email
              </label>
              <input id="email" name="email" type="email" className="input" required />
            </div>
            <div className="space-y-1">
              <label className="label" htmlFor="phone">
                Phone
              </label>
              <input id="phone" name="phone" className="input" required />
            </div>
          </div>

          <div className="grid gap-3 md:grid-cols-3">
            <div className="space-y-1">
              <label className="label" htmlFor="date">
                Date
              </label>
              <input id="date" name="date" type="date" className="input" required />
            </div>
            <div className="space-y-1">
              <label className="label" htmlFor="time">
                Time
              </label>
              <input id="time" name="time" type="time" className="input" required />
            </div>
            <div className="space-y-1">
              <label className="label" htmlFor="party_size">
                Party size
              </label>
              <input id="party_size" name="party_size" type="number" min={1} className="input" required />
            </div>
          </div>

          <div className="space-y-1">
            <label className="label" htmlFor="notes">
              Notes (optional)
            </label>
            <textarea id="notes" name="notes" rows={3} className="input" />
          </div>

          <button type="submit" className="btn-primary w-full md:w-auto">
            Confirm reservation
          </button>
        </form>
      </section>
    </div>
  );
}



