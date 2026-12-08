create table public.bookings (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users,
  patient_name text,
  phone text,
  notes text,
  price numeric,
  created_at timestamptz default now()
);

create table public.services (
  id serial primary key,
  name text not null,
  price_cents integer not null
);

alter table public.services enable row level security;
create policy "services are public" on public.services for select using (true);
